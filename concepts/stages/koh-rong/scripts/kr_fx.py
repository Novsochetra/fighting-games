"""Koh Rong's light: every glow, beam, halo and flame was painted on flat black and is turned here
into paint whose cover is its brightness (`bk_cut.glow`), so the game lays it over the scene as
light: the sea's glow in its forms, the lamps, the moon, the dusk, the flames, the lift's cue and
the ambush tells. Each sheet is cut into its shapes in reading order and named.
"""
import numpy as np
from PIL import Image

from kr_cut import array, fold, glow, picture, sheet_pieces, trimmed
from kr_sea import OVERLAP

# sheet: (scale, join, the names of its shapes in reading order; None drops one)
SHEETS = {
    'kr-fx-glow-rings': (0.12, 3, ['ring-thin', 'ring-soft', 'ring-pool', 'dashes', 'streak', 'pool-wide', 'pool-small',
                                   'prints', 'drip-a', 'drip-b', 'drip-c', 'drip-d', 'sparkle']),
    'kr-fx-glow-trails': (0.12, 2, ['trail-fish', 'trail-dart', 'trail-wake', 'trail-swimmer', 'school', 'jelly-0', 'jelly-1',
                                    'swirl', 'jelly-2', 'jelly-3']),
    'kr-fx-glow-splash': (0.12, 4, ['splash-0', 'splash-1', 'spout', 'splash-2', 'drops-0', 'bubble', 'arc', 'drop-a', 'drop-b']),
    'kr-fx-lamp': (0.14, 3, ['halo-lamp', 'pool-lamp', 'halo-small', 'cone-lamp', 'reflect-long', 'reflect-short', 'window', 'spark']),
    'kr-fx-moon': (0.2, 3, ['moon-glow', 'beam-short', 'moon-ring', 'moon-path', 'twinkle-a', 'shafts', 'star-small', 'twinkle-b',
                            'star-big', 'beam-long', 'shooting', 'twinkle-d']),
    'kr-fx-dusk': (0.2, 3, ['sun-glow', 'shaft-a', 'shaft-b', 'shaft-c', 'soft-glow', 'horizon', 'spark-a', 'spark-b']),
    'kr-fx-lift-ready': (0.14, 3, ['lift-ring', 'lift-column', 'arrows-up', 'lift-sparks', 'lift-halo', 'arrows-down', 'lift-stars',
                                   'bell-rings']),
    'kr-fx-ambush': (0.1, 3, ['eyes-0', 'eyes-1', 'glint', 'burst', 'eyes-2', 'eyes-3', 'puff', 'flicker']),
}


def shapes(name, scale, join):
    light = glow(name, scale)

    return [trimmed(piece) for _, piece in sheet_pieces(name, join=join, source=light)]


def named():
    out = {}
    for name, (scale, join, names) in SHEETS.items():
        found = shapes(name, scale, join)
        print(name, len(found), 'shapes for', len(names), 'names')
        out.update({label: piece for label, piece in zip(names, found) if label})

    return out


def frames(name, scale, count, prefix):
    # a sheet of `count` moments side by side: each cell, cut to the size of the largest
    light = array(glow(name, scale))
    width = light.shape[1] // count
    cells = [picture(light[:, i * width:(i + 1) * width]) for i in range(count)]
    boxes = [cell.getchannel('A').getbbox() for cell in cells]
    top = min(box[1] for box in boxes if box)
    bottom = max(box[3] for box in boxes if box)

    return {f'{prefix}-{i}': cell.crop((0, top, width, bottom)) for i, cell in enumerate(cells)}


def surf():
    # one long line of glowing surf, tiling sideways, for the sea strip's waterline
    light = array(glow('kr-fx-glow-surf', 504 / 1568))
    rows = np.nonzero(light[..., 3].max(axis=1) > 20)[0]
    band = light[rows.min():rows.max() + 1]
    # from just over its brightest line down, so the line lies on the waterline
    line = int(np.argmax(band[..., 3].mean(axis=1)))
    band = band[max(0, line - 2):]
    width = band.shape[1] - OVERLAP
    ramp = np.linspace(0, 1, OVERLAP)[None, :, None]
    band[:, :OVERLAP] = band[:, width:width + OVERLAP] * (1 - ramp) + band[:, :OVERLAP] * ramp

    return picture(band[:, :width])


def specks():
    light = array(glow('kr-fx-glow-specks', 0.125))

    return picture(light)


def faded(image, share):
    values = array(image)
    values[..., 3] *= share

    return picture(values)


def moon_trail(width=96, height=62, seed=9):
    # the moon's path on the far sea (round-3 row 12): a broken glitter of short flecks, silver down
    # its middle and pale sea-blue toward its sides, narrow under the horizon and widening toward
    # the shore, thinning out row by row as it nears the horizon; as light (cover is brightness)
    rng = np.random.default_rng(seed)
    values = np.zeros((height, width, 4))
    silver, blue = np.array([226, 238, 244]), np.array([118, 178, 204])
    for y in range(height):
        depth = (y + 1) / height
        half = 3 + (width / 2 - 4) * depth ** 0.85
        for _ in range(int(2 + 9 * depth)):
            off = rng.normal(0, half / 2.2)
            if abs(off) > half:
                continue

            length = int(rng.integers(1, 3 + int(3 * depth)))
            core = abs(off) < half * 0.35
            x = int(width / 2 + off)
            cover = (0.95 if core else 0.6) * (0.45 + 0.55 * depth) * (1 - 0.5 * abs(off) / half)
            for i in range(length):
                if 0 <= x + i < width:
                    values[y, x + i, :3] = silver if core else blue
                    values[y, x + i, 3] = max(values[y, x + i, 3], 255 * cover)

    return picture(values)


def ember(image, warmth=(255, 84, 10)):
    # a lamp's glow turned to the fire's own deep orange: laid on the hill's teal as light it comes
    # out amber, where the lamp's yellow came out a sour green
    values = array(image)
    values[..., :3] = warmth

    return picture(values)


def beam_cone(width=132, height=64):
    # the false beacon's light out of its lamp room, which stands over the screen's top: a soft cone
    # spilling from the top-left corner down and out over the yard, brightest along its axis and
    # gone before its far end, never a white bar
    ys, xs = np.mgrid[0:height, 0:width].astype(float)
    along = xs + 0.35 * ys
    across = ys - 0.32 * xs
    half = 3 + along * 0.22
    core = np.clip(1 - np.abs(across) / half, 0, 1) ** 1.5
    fade = np.clip(1 - along / (width * 1.05), 0, 1) ** 1.2
    values = np.zeros((height, width, 4))
    values[..., :3] = (214, 232, 226)
    values[..., 3] = 255 * core * fade

    return picture(values)


def deck_pool(width=60, height=9):
    # a lamp's light lying on the planks: a flat soft oval, warm, its ends fading to nothing so it
    # never stands as a box (round 4, row 10)
    ys, xs = np.mgrid[0:height, 0:width].astype(float)
    reach = np.sqrt(((xs - width / 2) / (width / 2)) ** 2 + ((ys - height / 2) / (height / 2)) ** 2)
    values = np.zeros((height, width, 4))
    values[..., :3] = (255, 176, 84)
    values[..., 3] = 255 * np.clip(1 - reach, 0, 1) ** 1.6 * 0.7

    return picture(values)


def tapered(beam, fade=56):
    # the beam's far end narrowed to a point and faded out over its last `fade` columns, never cut
    # off in steps (round 4, row 8); its apex is the picture's left middle
    values = array(beam)
    height, width = values.shape[:2]
    middle = (height - 1) / 2
    for x in range(width):
        left = width - x
        share = min(1.0, left / fade)
        half = middle * (0.35 + 0.65 * share)
        rows = np.abs(np.arange(height) - middle)
        values[:, x, 3] *= np.clip((half - rows) / 2 + 0.5, 0, 1) * share ** 1.5

    return picture(values)


def fx():
    out = named()
    out.update(frames('kr-fx-glow-step', 0.1, 7, 'step'))
    out.update(frames('kr-fx-flame', 0.1, 4, 'flame'))
    out.update(frames('kr-fx-glow-wash', 0.3, 3, 'wash'))
    out['glow-surf'] = surf()
    out['glow-specks'] = specks()
    out['moon-trail'] = moon_trail()
    # the names the game's lamp intro draws (lamp-intro.js)
    # at full strength, so they are painted at the cover a lamp's halo and pool should have
    out['halo-amber'] = faded(out['halo-lamp'], 0.36)
    out['pool-amber'] = faded(out['pool-lamp'], 0.28)
    out["pool-ember"] = ember(faded(out["pool-lamp"], 0.55))
    out['halo-ember'] = ember(faded(out['halo-lamp'], 0.45), (255, 110, 30))
    out['beam-cone'] = beam_cone()
    out['beam-long'] = tapered(out['beam-long'])
    out['pool-deck'] = deck_pool()

    return {name: fold(image, 32) for name, image in out.items()}
