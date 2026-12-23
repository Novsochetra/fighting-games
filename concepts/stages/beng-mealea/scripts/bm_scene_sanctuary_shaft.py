"""The mouth of the shaft the hoist came up: the gallery the raiders broke into (bm_scene_sanctuary_adit.py),
under it the ride's own far wall (bm_scene_hoist.py), all of it framed in broken stone. The same picture stands under the
hoist at rest and slides in with it on the ride, so nothing changes as he steps off. Made again
whenever the ride's wall is."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, onto, palette_of, toward
from bm_inks import SHADE, STONE
from bm_kit_heap_faces import planes
from bm_kit_heap_light import patchy, shaded
from bm_kit_heap_pack import Field, fill_with
from bm_kit_heap_shapes import block
from bm_kit_matter import calmed, paint
from bm_scene_field_roots import limb
from bm_scene_sanctuary_adit import beam, in_use
from bm_scene_sanctuary_blocks import pile
from bm_scene_sanctuary_crypt import LEFT as COURT_LEFT, TOP as COURT_TOP
from bm_scene_sanctuary_face import stones
from bm_scene_sanctuary_fig import barked
from bm_scene_sanctuary_heaps import FACE

# the rows of it the court shows, and with those that lie on the ride over the courses under the court
# and the stones that hang from them: these are the wall's own, row for row
SHOWN, DEEP = 64, 176
WIDE = 96
# the wall's first column under the deck as it comes to rest, and the rows after which its stones repeat
LEFT, ROUND = 68, 192
# the row under the sill of the hole in it
SILL = 65


def wall():
    whole = Image.open(BACKDROPS / 'ride/hoist-back.png').convert('RGBA').crop((LEFT, 0, LEFT + WIDE, ROUND))
    out = Image.new('RGBA', (WIDE, DEEP))
    out.paste(whole.crop((0, ROUND - SHOWN, WIDE, ROUND)), (0, 0))
    out.paste(whole.crop((0, 0, WIDE, DEEP - SHOWN)), (0, SHOWN))
    # a throat: darkest right under the deck, and all its own light where the ride's wall takes over
    shade = np.array(SHADE['heap'], float)

    return toward(toward(out, shade, 0.74, (52, 124, -0.74)), shade, 0.3, (14, 44, -0.3))


def lined(wall):
    """The raiders' hole in it with its props, and under its sill the ride's own wall, in the shade of that first."""
    out = Image.fromarray(np.asarray(wall).copy())
    pixels = np.asarray(out).astype(float)
    rows = np.arange(DEEP)
    dark = np.where(rows < SILL + 5, 0.72, np.where(rows < SILL + 13, 0.5, np.where(rows < SILL + 24, 0.25, 0)))[:, None, None]
    pixels[..., :3] += (np.array(SHADE['heap'], float) - pixels[..., :3]) * dark
    out = Image.fromarray(pixels.round().astype(np.uint8))
    out.paste(under_deck(in_use()), (0, SILL - 55))
    out.paste(beam(), (0, SILL - 66))

    return out


def under_deck(image):
    """What is close under the deck is in its shade, in two steps."""
    pixels = np.asarray(image).astype(float)
    rows = np.arange(len(pixels))
    much = np.where(rows < 7, 0.5, np.where(rows < 12, 0.22, 0))[:, None, None]
    pixels[..., :3] += (np.array(SHADE['heap'], float) - pixels[..., :3]) * much

    return Image.fromarray(pixels.round().astype(np.uint8))


def slabs():
    """The ends of the court's lowest floor, broken off where the shaft was driven through it, and the roots that
    hang from them."""
    light = np.full((DEEP, WIDE), np.nan)
    limb(light, [(90, 26, 1.6), (85, 36, 1.3), (87, 48, 0.9), (84, 58, 0.5)], 6, 0.5)
    ends = pile((WIDE, DEEP), [
        (2, 20, 26, 9, 4), (1, 30, 17, 8, -8), (0, 44, 14, 12, 10), (94, 18, 30, 9, -3), (96, 28, 20, 9, 9), (97, 42, 13, 13, -14), (0, 58, 16, 10, -6), (96, 57, 18, 11, 5),
    ], 41, looks={0: dict(split=(8, 3)), 3: dict(band=1)}, moss=0.4)
    out = barked(light, 0.9)
    out.alpha_composite(ends)

    return out


def jambs(seed=4):
    """Broken stone down either side, its inner edge as it fell."""
    field = Field((WIDE + 32, DEEP))
    random = np.random.default_rng(seed)
    rows, columns = np.mgrid[0:DEEP, 0:WIDE + 32]
    reach = np.interp(rows[:, 0], np.arange(0, DEEP + 1, 8), random.uniform(6, 14, DEEP // 8 + 1))[:, None]
    open_air = (columns >= reach) & (columns < WIDE - reach[::-1]) | (columns >= WIDE)
    for i, (count, wides, talls) in enumerate(((26, (11, 17), (8, 12)), (90, (6, 10), (5, 8)), (120, (3, 5), (3, 4)))):
        made = [block(random.uniform(*wides), random.uniform(*talls), random.uniform(-24, 24), random) for _ in range(12)]
        fill_with(field, made, count, seed + i, 1, '', blocked=open_air)

    tones = shaded(field, FACE, seed + 9) + np.where(field.labels >= 0, planes(field.labels, field.count, seed + 3) * 0.8, 0)
    # deeper stones are darker ones
    tones = calmed(tones) - np.clip((rows - 20) / 60, 0, 1.2)
    # its outer edge is as broken as its inner one, or it would be seen as a picture's side
    rim = 3 + patchy((DEEP, 32), (9, 9), seed + 6)[0] * 3
    outer = (columns < rim[:, None]) | (columns >= WIDE - rim[::-1, None])
    packed = (field.labels >= 0) | (~open_air & ~outer & (columns < WIDE))

    return Image.fromarray(paint(np.where(packed, tones, np.nan), STONE['heap'])).crop((0, 0, WIDE, DEEP))


def outside(frame):
    """Beyond the frame's stones on either side, where the court's own ground is seen."""
    solid = np.asarray(frame)[..., 3] > 0

    return (np.cumsum(solid, 1) == 0) | (np.cumsum(solid[:, ::-1], 1)[:, ::-1] == 0)


# where the picture stands on the screen
AT = (8, 152)


def under_court(pixels):
    """Clear wherever a stone of the court reaches in over it: the ride lays this picture over the court's own."""
    solid = np.asarray(stones())[..., 3] > 0
    rows, columns = np.nonzero(solid)
    rows, columns = rows + COURT_TOP - AT[1], columns + COURT_LEFT - AT[0]
    here = (rows >= 0) & (columns < WIDE)
    pixels[rows[here], columns[here]] = 0

    return pixels


def mouth():
    frame = jambs()
    pixels = np.asarray(lined(wall())).copy()
    pixels[outside(frame)] = 0
    out = Image.fromarray(pixels)
    out.alpha_composite(frame)
    out.alpha_composite(slabs())

    out = onto(out, palette_of([out], 40))

    return Image.fromarray(under_court(np.asarray(out).copy()))
