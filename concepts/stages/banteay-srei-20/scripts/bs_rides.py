"""The two rides between zones and the two hollow back walls.

bsHoist (Burning Galleries up to the Library Terraces):
    hoist-lift          the plank deck on four chains with its lantern, 106 w (its deck row printed)
    hoist-lift-glow     the same with its lantern lit (the ready cue)
    shaft-terrace       the terrace's great wall, 384 x 832 (bs_hoist_wall.py)
    hoist-frame         a timber frame post passing close in front (repeat it up the shaft)
    hoist-head          the treadwheel and the terrace's edge the lift stops at
bsFall (the great gate's floor gives way into the galleries):
    fall-hole           the broken floor, 96 x 64
    fall-shaft          what he falls past, 384 x 684: the gate's foundations into smoke and fire
    fall-debris         paving, a beam and roof tiles falling with him, 384 x 300 (repeats)
backs:
    back-hollow         the hollow under the wall-walk: teal stone, a fire niche, hanging roots
    back-gallery        the burning gallery's hall: sooted stone, fire behind its windows
"""
import numpy as np
from PIL import Image

from bs_art import (AIR, array, black_fx, contact, dithered_alpha, fold, guard, keyed, painting, picture, pieces, resized,
                    rimmed, save, toward, trimmed)
from bs_cut import filled_holes

SOOT = (40, 28, 28)
EMBER = (230, 110, 50)


def column_ramp(image, top_colour, top_share, foot_colour, foot_share):
    # the wall leans toward one colour at its top and another at its foot, row by row
    values = array(image.convert('RGBA'))
    share = np.linspace(0, 1, values.shape[0])[:, None, None]
    top = (np.array(top_colour) - values[..., :3]) * top_share * (1 - share)
    foot = (np.array(foot_colour) - values[..., :3]) * foot_share * share ** 1.5
    values[..., :3] += top + foot

    return picture(values)


def counterweight():
    # the hoist's stone counterweight on its own chain, passing down as the deck goes up
    found = pieces(keyed('bs-lift-gears'), join=4)
    weight = trimmed(resized(found[5][1], 30 / found[5][1].height))
    chain = trimmed(resized(found[7][1], 0.1))
    out = Image.new('RGBA', (max(weight.width, chain.width), 200 + weight.height))
    for y in range(0, 200, chain.height):
        out.alpha_composite(chain, ((out.width - chain.width) // 2, y))

    out.alpha_composite(weight, ((out.width - weight.width) // 2, 200))

    return guard(fold(rimmed(out, AIR['burn']['sun'], 1, 0.3), 24))


def hoist_chain():
    # the lift's hauling chain running up the shaft behind the deck, repeated
    chain = trimmed(resized(pieces(keyed('bs-lift-gears'), join=4)[7][1], 0.1))
    out = Image.new('RGBA', (chain.width, chain.height * 4))
    for y in range(0, out.height, chain.height):
        out.alpha_composite(chain, (0, y))

    return guard(fold(out, 16))


# the galleries' smoke ceiling, the colour of back-smoke's top rows, that a shaft's foot dissolves into
SMOKE_TOP = (62, 14, 4)


def into_smoke(image, rows):
    # the last `rows` rows lean into the smoke and thin away, dithered, so the picture never ends
    # on a hard edge over the galleries' sky
    values = array(image.convert('RGBA'))
    share = np.clip((np.arange(values.shape[0]) - (values.shape[0] - rows)) / rows, 0, 1)[:, None]
    values[..., :3] += (np.array(SMOKE_TOP) - values[..., :3]) * (share[..., None] * 0.8)
    values[..., 3] *= 1 - share ** 1.5

    return dithered_alpha(picture(values), levels=(0, 255))


def lift(lit=False):
    image = trimmed(resized(keyed('bs-lift'), 106 / 945))
    if not lit:
        values = array(image)
        bright = values[..., :3].mean(axis=2) > 190
        values[bright, :3] *= 0.55
        image = picture(values)

    return guard(fold(rimmed(image, AIR['burn']['sun'], 1, 0.3), 40))


def deck_row(image):
    alpha = np.asarray(image.getchannel('A')) > 0

    return int(next(y for y in range(image.height) if alpha[y].mean() > 0.8))


def frame_post():
    # a plain timber guide post close in front, iron-banded, its right edge in the light: no rungs,
    # so it never reads as a ladder
    rng = np.random.default_rng(5)
    values = np.zeros((106, 10, 4))
    values[..., 3] = 255
    grain = np.array([(52, 36, 30), (64, 44, 34), (46, 32, 28)], dtype=float)
    values[..., :3] = grain[rng.integers(0, 3, (106, 10))]
    values[:, 0, :3] = (24, 18, 18)
    values[:, 8, :3] = (150, 96, 60)
    values[:, 9, :3] = (30, 20, 20)
    for y in (12, 60):
        values[y:y + 3, :, :3] = (44, 46, 52)
        values[y, :, :3] = (110, 108, 112)

    return guard(fold(picture(values), 16))


def head():
    image = trimmed(resized(keyed('bs-lift-head'), 0.2))

    return guard(fold(rimmed(image, AIR['terrace']['sun'], 1, 0.3), 48))


def carved_courses(out):
    # a lotus band and a band of rosettes across the foundations, as the gate's own base carries
    found = [image for _, image in pieces(keyed('bs-tile-blocks-carved'), join=4)]
    for index, y in ((1, 96), (3, 240), (1, 400)):
        block = toward(trimmed(resized(found[index], size=(16, 16))), (110, 52, 44), 0.25)
        for x in range(0, 384, 16):
            out.alpha_composite(block, (x, y))


def broken_courses(out, seed=4):
    # blocks fallen out of the courses: a dark warm recess where each was, its lip lit on the right
    rng = np.random.default_rng(seed)
    values = array(out)
    for _ in range(26):
        x, y = int(rng.integers(0, 23)) * 16 + 4 * (rng.random() < 0.5), int(rng.integers(2, 32)) * 16
        width = 16 * int(rng.integers(1, 3))
        values[y:y + 16, x:x + width, :3] = values[y:y + 16, x:x + width, :3] * 0.3 + np.array((30, 16, 16)) * 0.7
        values[y:y + 16, min(383, x + width - 1), :3] = (220, 140, 100)
        values[y + 15, x:x + width, :3] = (60, 30, 26)

    out.paste(picture(values))


def shaded_left(out):
    # the sun is on the right: the shaft's left side lies in deep teal shade
    values = array(out)
    share = np.clip(1 - np.arange(384) / 160, 0, 1)[None, :, None] * 0.45
    values[..., :3] += (np.array((26, 46, 54)) - values[..., :3]) * share
    out.paste(picture(values))


def hanging_roots(out):
    rng = np.random.default_rng(9)
    values = array(out)
    # roots of the trees on the wall above, hanging long down the shaft, two pixels thick, lit on
    # their right
    for start_x in (10, 40, 96, 132, 188, 236, 266, 312, 352, 372):
        x = start_x
        for y in range(0, int(rng.integers(140, 300))):
            values[y, x:x + 2, :3] = (34, 26, 20)
            values[y, min(383, x + 2), :3] = (176, 146, 84) if y % 4 else (128, 104, 60)
            if y % 9 == 0:
                values[y, max(0, x - 1), :3] = (120, 112, 52)
            x = int(np.clip(x + rng.integers(-1, 2) * (rng.random() < 0.25), 1, 380))

    out.paste(picture(values))


def vignette(out):
    # the shaft darkens toward its foot and its sides, so the landing below reads lit
    values = array(out)
    rows = np.clip((np.arange(684) - 380) / 200, 0, 1)[:, None]
    sides = (np.abs(np.arange(384) - 192) / 192)[None, :] ** 2
    dark = np.clip(rows * 0.55 + sides * 0.3, 0, 0.75)[..., None]
    values[..., :3] *= 1 - dark
    out.paste(picture(values))

    return out


def fall_light():
    # dawn through the hole in the floor above: a warm shaft widening down, thinning to nothing
    ys, xs = np.mgrid[0:684, 0:240]
    down = ys / 683
    half = 40 + down * 110
    across = np.clip(1 - np.abs(xs - 120 + down * 40) / half, 0, 1)
    cover = across ** 1.0 * np.clip(1 - down * 1.0, 0, 1) * 160
    colour = np.broadcast_to(np.array((255, 214, 150), dtype=float), (684, 240, 3))
    shaft = dithered_alpha(picture(np.dstack([colour, cover])), levels=(0, 40, 80, 120, 160))

    return motes(shaft, across * np.clip(1 - down, 0, 1))


def motes(shaft, inside, seed=17):
    # dust turning in the light: bright specks only where the shaft is
    rng = np.random.default_rng(seed)
    values = array(shaft)
    for _ in range(140):
        y, x = int(rng.integers(0, 600)), int(rng.integers(0, 240))
        if inside[y, x] > 0.25:
            values[y, x] = (255, 240, 200, 230)

    return picture(values)


def fall_embers():
    # burning fragments falling past close to the eye, faster than the shaft: flame frames on
    # charred bits, wide apart
    flames = [trimmed(resized(image, 9 / image.height)) for _, image in pieces(black_fx('bs-fx-flame-small').convert('RGBA'), join=6)[:4]]
    rng = np.random.default_rng(23)
    out = Image.new('RGBA', (384, 400))
    for i in range(7):
        x, y = int(rng.integers(10, 370)), int(rng.integers(0, 380))
        chunk = picture(np.dstack([np.full((4, 6, 3), 40.0), np.full((4, 6), 255.0)]))
        out.alpha_composite(chunk, (x, y + 8))
        out.alpha_composite(flames[i % 4], (x - 1, y))

    return guard(fold(out, 24))


def fall_shaft():
    # the great gate's foundations: stone in running courses, carved blocks and roots near the top,
    # sinking into the galleries' smoke and firelight; the foot is the smoke ceiling itself
    stone = painting('bs-tile-terrace-fill').convert('RGBA').resize((154, 154), Image.Resampling.LANCZOS)
    stone = toward(stone, (96, 46, 40), 0.35)
    out = Image.new('RGBA', (384, 684), SMOKE_TOP + (255,))
    for row, y in enumerate(range(0, 684, 16)):
        for x in range(-((row % 2) * 8), 384, 154):
            out.paste(stone.crop((0, (row * 16) % 144, 154, (row * 16) % 144 + 16)), (x, y))

    carved_courses(out)
    broken_courses(out)
    shaded_left(out)
    hanging_roots(out)
    out = column_ramp(out, (110, 58, 52), 0.25, (200, 90, 36), 0.7)
    out = vignette(out)
    smoke = into_smoke(out, 200)
    floor = Image.new('RGBA', out.size, SMOKE_TOP + (255,))
    floor.alpha_composite(smoke)

    return guard(fold(floor, 48)).convert('RGB')


def fall_debris():
    found = [image for _, image in pieces(keyed('bs-fx-falling'), join=6)]
    rubble = [image for _, image in pieces(keyed('bs-tile-rubble'), join=6)]
    picks = [(found[0], 0.12, 40, 30), (found[2], 0.12, 240, 90), (found[3], 0.1, 120, 180), (rubble[0], 0.1, 300, 230),
             (rubble[4], 0.12, 60, 250), (found[1], 0.12, 200, 10), (rubble[2], 0.1, 330, 140)]
    out = Image.new('RGBA', (384, 300))
    for image, scale, x, y in picks:
        out.alpha_composite(trimmed(resized(image, scale)), (x, y))

    return guard(fold(grit(out), 40))


def grit(out, seed=12):
    # falling grit in short streaks, and burning bits glinting orange among it
    rng = np.random.default_rng(seed)
    values = array(out)
    for i in range(90):
        x, y = int(rng.integers(0, 384)), int(rng.integers(0, 296))
        burning = i % 6 == 0
        colour = (255, 170, 70) if burning else (150, 110, 90)
        values[y:y + (1 if burning else 3), x, :3] = colour
        values[y:y + (1 if burning else 3), x, 3] = 255
        if burning and x + 1 < 384:
            values[y, x + 1, :3], values[y, x + 1, 3] = (220, 90, 40), 255

    return picture(values)


def wall_cells():
    from bs_cut import OUT

    kit = Image.open(OUT / 'kit-bs-wall.png').convert('RGBA')

    return [kit.crop((x * 16, 0, x * 16 + 16, 16)) for x in range(8)], [kit.crop((x * 16, 16, x * 16 + 16, 32)) for x in range(8)]


def broken_sides(values, rng, top=0):
    # the courses the floor broke out of, on both sides: each row ends at its own jagged column
    height = values.shape[0]
    _, fill = wall_cells()
    depths = {}
    for y in range(top, height):
        for side in (0, 1):
            if y % 4 == 0 or side not in depths:
                depths[side] = 6 + int(rng.integers(0, 5)) + (3 if (y // 8) % 2 else 0)
            depth = depths[side]
            cell = np.asarray(fill[(y // 16 + side * 3) % 8]).astype(float)
            xs = range(0, depth) if side == 0 else range(96 - depth, 96)
            for x in xs:
                values[y, x] = cell[y % 16, x % 16]
            edge = depth if side == 0 else 95 - depth
            values[y, edge, :3], values[y, edge, 3] = ((30, 18, 18) if side == 0 else (210, 140, 100)), 255


def hole_roots(values, rng, length):
    for x in (14, 30, 61, 79):
        for y in range(2, 2 + int(rng.integers(length // 2, length))):
            if y >= values.shape[0]:
                break
            values[y, x, :3], values[y, x, 3] = (52, 44, 30), 255
            values[y, x + 1, :3], values[y, x + 1, 3] = (150, 126, 74), 255
            x += int(rng.integers(-1, 2)) * (rng.random() < 0.3)


def fall_hole():
    # the gate's floor broken open: the paving's broken lip round a dark warm drop, the courses it
    # broke out of jagged on both sides, roots hanging into it
    rng = np.random.default_rng(7)
    rows = np.linspace(0, 1, 64)[:, None, None]
    values = np.zeros((64, 96, 4))
    values[..., :3] = np.array((74, 36, 28)) * (1 - rows ** 0.7) + np.array((16, 10, 12)) * rows ** 0.7
    values[..., 3] = 255
    broken_sides(values, rng)
    tops, _ = wall_cells()
    for x in range(0, 96, 16):
        lip = np.asarray(tops[x // 16 % 8]).astype(float)
        for column in range(16):
            hang = 3 + int(rng.integers(0, 5)) if 8 <= x + column < 88 else 16
            values[:hang, x + column] = lip[:hang, column]
            values[hang, x + column, :3] = (34, 20, 20)

    hole_roots(values, rng, 40)

    return guard(fold(picture(values), 40))


def fall_hole_shaft():
    # the shaft under the hole, 16 rows that repeat down: dark, its broken sides, a root or two
    rng = np.random.default_rng(11)
    values = np.zeros((16, 96, 4))
    values[..., :3], values[..., 3] = (18, 12, 14), 255
    broken_sides(values, rng)

    return guard(fold(picture(values), 24))


def beam_falling():
    # a roof beam let go burning: charred, its cracks glowing, small flames along its top
    beam = trimmed(resized(pieces(keyed('bs-fx-falling'), join=6)[1][1], 34 / 401))
    flames = [trimmed(resized(image, 7 / image.height)) for _, image in pieces(black_fx('bs-fx-flame-small').convert('RGBA'), join=6)[:3]]
    out = Image.new('RGBA', (beam.width + 2, beam.height + 7))
    for flame, x in zip(flames, (4, 14, 24)):
        out.alpha_composite(flame, (x, 7 - flame.height + 2))
    out.alpha_composite(beam, (1, 7))

    return guard(fold(out, 32))


def back(width, height, colour, share, extras):
    texture = painting('bs-tile-backwall').convert('RGBA').resize((160, 160), Image.Resampling.LANCZOS)
    out = Image.new('RGBA', (width, height))
    for x in range(0, width, 160):
        out.paste(texture.crop((0, 160 - height, 160, 160)), (x, 0))

    out = toward(out, colour, share)
    for image, x, foot in extras:
        out.alpha_composite(image, (x, foot - image.height))

    return guard(fold(out, 40))


def backs():
    niche = trimmed(resized(pieces(keyed('bs-tile-braziers'), join=8)[0][1], 24 / 306))
    root = trimmed(resized(keyed('bs-tile-wall-dress', box=(1110, 480, 1310, 760)), 0.1))
    window = trimmed(resized(filled_holes(keyed('bs-wall-mid', box=(60, 380, 140, 480))), 0.22))
    hollow = back(96, 48, (24, 46, 54), 0.25, [(niche, 36, 44), (root, 8, root.height), (root, 76, root.height)])
    gallery = back(160, 56, SOOT, 0.45, [(window, 20, 40), (window, 70, 40), (window, 120, 40)])

    return {'back-hollow': hollow, 'back-gallery': gallery}


def opening():
    # the shaft the hoist comes up through in the terrace's floor, and the stone curb round it
    shaft = back(104, 64, SOOT, 0.5, [])
    shaft = column_ramp(shaft, (30, 22, 24), 0.6, EMBER, 0.3)
    curb = c_strip('bs-tile-terrace-top', 112, 8)

    return {'hoist-opening-shaft': guard(fold(shaft, 32)), 'hoist-opening-curb': curb}


def c_strip(name, width, height):
    band = trimmed(resized(keyed(name), 16 / 71))
    alpha = np.asarray(band.getchannel('A')) > 0
    top = int(next(y for y in range(band.height) if alpha[y].mean() > 0.9))

    return guard(fold(band.crop((0, top, width, top + height)), 24))


def build():
    # the hoist's wall is round 2's, built from the plan's shaft-wall painting
    from bs_hoist_wall import terrace_wall as hoist_wall

    lifted = lift()
    out = {
        'hoist-lift': lifted,
        'hoist-lift-glow': lift(True),
        'shaft-terrace': hoist_wall(),
        'hoist-frame': frame_post(),
        'hoist-head': head(),
        'fall-hole': fall_hole(),
        'fall-hole-shaft': fall_hole_shaft(),
        'dress/beam-falling': beam_falling(),
        'fall-shaft': fall_shaft(),
        'fall-debris': fall_debris(),
        'fall-light': fall_light(),
        'fall-embers': fall_embers(),
        'hoist-weight': counterweight(),
        'hoist-chain': hoist_chain(),
    }
    out.update(backs())
    out.update(opening())
    print('hoist-lift deck row', deck_row(lifted))

    return out


if __name__ == '__main__':
    made = build()
    for name, image in made.items():
        save(image, f'{name}.png')
        print(name, image.size)

    contact([(n, im.convert('RGBA')) for n, im in made.items() if n not in ('shaft-terrace', 'fall-shaft')], 'rides.png', 2)
