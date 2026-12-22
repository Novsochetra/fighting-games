"""The mission's crossings, each picture on the painting's own pixels, a pixel of it to a pixel of the
world:

    boats      sp-raft, sp-brick-raft, sp-canoe, -empty, -wreck     assets/sprites/boats/
    landings   sp-stage-near, sp-stage-far                          assets/sprites/lake/
    water      lake, lake-front, sp-ferry-rope, dress/pass-*        assets/backdrops/sambor-prei-kuk/
    fall       fall-hole-shaft, fall-shaft, fall-roots, fall-debris   (sp_ride_fall.py)
    hoist      sp-hoist, sp-hoist-lit, basket, shafts, opening   (sp_ride_hoist.py; its poles sp_ride_front.py)

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_rides.py [boats canoes landings water fall hoist]; sp_pack.py after it
"""
import sys

import numpy as np
from PIL import Image

import sp_art as art
import sp_ride_fall
import sp_ride_hoist
import sp_zone_raft_boats as raft_art
import sp_zone_raft_canoes as canoe_art
import sp_zone_raft_passing as passing_art
from sp_zone_raft_legs import beam_carried_out, standing_in_water
from sp_zone_raft_logs import log_raft
from sp_zone_raft_moor import moored

BOATS = 'sprites/boats'
LAKE = 'sprites/lake'
BACK = 'backdrops/sambor-prei-kuk'
SPRITE_COLOURS = 24


def cut(name, box, leaves=True):
    picture = art.keyed(name, box, leaves)

    return picture.crop(picture.getbbox())


def finish(image, colours=SPRITE_COLOURS):
    return art.onto(image, art.palette_of([image], colours))


def without(image, box):
    values = np.asarray(image).copy()
    left, top, right, bottom = box
    values[top:bottom, left:right] = 0

    return Image.fromarray(values, 'RGBA')


def narrowed(image, drops):
    # takes whole columns of plain planking out, so no pixel is scaled
    keep = np.ones(image.width, bool)
    for start, end in drops:
        keep[start:end] = False

    return Image.fromarray(np.asarray(image)[:, keep], 'RGBA')


def warmed(image, share=0.35):
    # the painter's grey-blue wood, brought to the dry forest's own timber; its teal shade stays
    values = np.asarray(image).astype(float).copy()
    light = values[..., :3].mean(axis=2, keepdims=True)
    wood = np.clip(light * np.array([[[1.22, 0.98, 0.70]]]), 0, 255)
    amount = share * np.clip((light - 60) / 90, 0, 1)
    values[..., :3] += (wood - values[..., :3]) * amount

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def speckless(image):
    # the ground's own pink, folded to specks of dark red along a rope or an edge, goes to dark wood
    values = np.asarray(image).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    values[(values[..., 3] > 0) & (red > green + 24) & (blue > green - 14) & (red < 130), :3] = (58, 42, 36)

    return Image.fromarray(values, 'RGBA')


def boats():
    raft = speckless(warmed(cut('sp-raft-r2b', (39, 340, 1000, 610))))
    # the second raft is lashed logs, drawn by sp_zone_raft_logs.py, so the two do not read as one hull
    art.save(finish(Image.fromarray(log_raft(), 'RGBA')), f'{BOATS}/sp-raft.png')

    # the first raft of the two carries the raiders' bricks in place of the lamp post
    sheet = raft_art.brick_raft(raft)
    art.save(finish(sheet), f'{BOATS}/sp-brick-raft.png')

    canoes()
    print('raft', raft.size, 'brick raft', sheet.size)


def canoes():
    for name, picture in (('sp-canoe', canoe_art.canoe()), ('sp-canoe-empty', canoe_art.canoe(crewed=False)), ('sp-canoe-wreck', canoe_art.wreck())):
        art.save(finish(picture, 20), f'{BOATS}/{name}.png')


def framed(image):
    # a landing never touches its frame's top or right edge
    sheet = Image.new('RGBA', (image.width + 1, image.height + 1))
    sheet.alpha_composite(image, (0, 1))

    return sheet


def landings():
    # its painted flame goes: the game burns its own there
    near = without(warmed(cut('sp-raft-landings-r2b', (79, 44, 656, 629)), 0.8), (80, 14, 96, 27))
    art.save(beam_carried_out(finish(standing_in_water(framed(speckless(near))), 32)), f'{LAKE}/sp-stage-near.png')
    # its timber alone: the causeway's own stones carry on from under it
    far = without(warmed(cut('sp-raft-landings-r2b', (911, 44, 1204, 628)), 0.8), (16, 68, 49, 100))
    art.save(finish(moored(standing_in_water(framed(speckless(far)))), 32), f'{LAKE}/sp-stage-far.png')
    print('near', near.size, 'far', far.size)


# the moat from under the sky's shine to the deep: read off the right end of sp-moat-surface
WATER = [(196, 226, 208), (128, 186, 170), (78, 146, 140), (48, 116, 116), (34, 94, 98), (26, 76, 84), (20, 60, 70)]
SHINE = (238, 246, 220)
GOLD = (240, 214, 150)


def dashes(out, rng, *, row, count, length, colour):
    width = out.shape[1]
    for _ in range(count):
        start, size = rng.integers(width), rng.integers(*length)
        out[row, (start + np.arange(size)) % width, :3] = colour


def lake():
    width, height = 504, 48
    rng = np.random.default_rng(7)
    out = np.zeros((height, width, 4), np.uint8)
    out[..., 3] = 255
    for row in range(height):
        depth = min(len(WATER) - 1, 1 + int((row / 7) ** 0.9))
        out[row, :, :3] = WATER[depth]
        reach = 6 + row
        dashes(out, rng, row=row, count=14, length=(reach // 2, reach * 2), colour=WATER[max(0, depth - 1)])
        dashes(out, rng, row=row, count=10, length=(reach // 2, reach * 2), colour=WATER[min(len(WATER) - 1, depth + 1)])
        if row % 3 == 1:
            dashes(out, rng, row=row, count=3, length=(2, 8), colour=SHINE if row % 2 else GOLD)

    out[0, :, :3] = WATER[1]
    # its far edge catches the sky on three rows, in short runs: on one row it is a ruled line across the picture
    for row, count in ((0, 13), (1, 9), (2, 8)):
        dashes(out, rng, row=row, count=count, length=(3, 13), colour=SHINE)

    dashes(out, rng, row=0, count=16, length=(3, 15), colour=WATER[2])
    art.save(Image.fromarray(out, 'RGBA'), f'{BACK}/lake.png')


def lake_front():
    width, height = 432, 20
    rng = np.random.default_rng(11)
    out = np.zeros((height, width, 4), np.uint8)
    swell = np.round(4 + 1.2 * np.sin(np.arange(width) / width * 2 * np.pi * 9) + 0.8 * np.sin(np.arange(width) / width * 2 * np.pi * 4)).astype(int)
    for x, top in enumerate(swell):
        out[top:, x] = (*WATER[4], 205)
        out[top, x] = (*SHINE, 235) if (x * 7919 % 31) > 5 else (*WATER[1], 235)
        out[top + 1, x] = (*WATER[2], 225)

    for row in range(8, height):
        for tone, count in ((WATER[3], 8), (WATER[5], 7), (WATER[1], 2)):
            dashes(out, rng, row=row, count=count, length=(6, 26), colour=tone)

    path = art.GAME / BACK / 'lake-front.png'
    Image.fromarray(out, 'RGBA').save(path, optimize=True)


def rope():
    # the ferry's rope over the whole water, from the ring on one landing's post to the other's
    width, sag = 983, 12
    tones = art.palette_of([warmed(cut('sp-raft-landings-r2b', (1040, 200, 1130, 395)))], 5)
    tones = tones[np.argsort(tones.sum(axis=1))]
    out = np.zeros((sag + 5, width, 4), np.uint8)
    for x in range(width):
        y = int(round(sag * (1 - ((x - width / 2) / (width / 2)) ** 2)))
        twist = (x // 2) % 3
        out[y, x] = (*tones[-1 if twist else -2], 255)
        out[y + 1, x] = (*tones[2 if twist else 1], 255)
        out[y + 2, x] = (*tones[0], 255)

    art.save(Image.fromarray(out, 'RGBA'), f'{BACK}/sp-ferry-rope.png')


def hazed(image, share=0.2, haze=(150, 186, 190)):
    values = np.asarray(image).astype(float).copy()
    values[..., :3] += (np.array(haze) - values[..., :3]) * share

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


# the pier stumps and the sunk pinnacle that pass too are laid brick by brick (sp_zone_raft_stumps.py, _pinnacle.py),
# the lotus is drawn (sp_zone_raft_lotus_late.py)
PASSING = {
    'post': (780, 343, 886, 579), 'snag': (896, 188, 1082, 579),
}


def passing(names=tuple(PASSING)):
    # they pass close behind the fight, so they stand back a little into the light over the water
    for name in names:
        picture = hazed(cut('sp-ride-passing-r2', PASSING[name]), 0.1)
        picture = passing_art.in_the_sun(name, picture)
        art.save(finish(picture), f'{BACK}/dress/pass-{name}.png')


# the Tonle Sap's egrets were painted for its night: the same bird by day, lightest to darkest
EGRET = [(255, 252, 238), (238, 232, 212), (204, 204, 194), (150, 164, 166), (96, 116, 124), (60, 66, 76)]


def egret():
    night = np.asarray(Image.open(art.GAME / LAKE / 'egret.png').convert('RGBA')).copy()
    solid = night[..., 3] > 0
    light = night[..., :3].mean(axis=2)
    ranks = np.digitize(light, (196, 168, 140, 105, 70))
    night[solid, :3] = np.array(EGRET)[ranks[solid]]
    art.save(Image.fromarray(canoe_art.inked(night), 'RGBA'), f'{LAKE}/sp-egret.png')


def wake():
    # the still water a hauled raft parts (sp_zone_raft_boats.py)
    art.save(canoe_art.wake(), f'{LAKE}/sp-wake.png')


def water():
    wake()
    egret()
    lake()
    lake_front()
    rope()
    passing()


MAKERS = {'boats': boats, 'canoes': canoes, 'landings': landings, 'water': water, 'fall': sp_ride_fall.main, 'hoist': sp_ride_hoist.main}

if __name__ == '__main__':
    for name in sys.argv[1:] or MAKERS:
        MAKERS[name]()
