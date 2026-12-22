"""What stands on the Brick Terraces: a sandstone gallery that has lost its end, the wall with the false
door, the drain tunnel's mouth in the collapse and the lintel and frame that fell."""
import numpy as np
from PIL import Image

from pd_hill_pieces import piece
from pd_dress_hill_tone import toned
from pd_kit_matter import paint
from pd_kit_terrace import MOSS, PAVING
from pd_zone_terraces_wall import Wall

DEEP = (46, 26, 26)
BACK = (154, 116, 104)
WARM_STONE = np.array([(70, 56, 44), (112, 90, 66), (146, 120, 90), (176, 148, 112), (202, 174, 134), (224, 200, 160), (242, 224, 188)], float)


class Slab:
    """A clear sheet of tones that dressed sandstone is laid on, block by block, lit from the upper left."""

    def __init__(self, width, height, seed, grain=0.33):
        self.tones = np.full((height, width), np.nan)
        self.random = np.random.default_rng(seed)
        self.grain = grain

    def block(self, left, top, wide, tall, base=3.6):
        own = base + self.random.normal(0, 0.25)
        tones = own + self.random.normal(0, self.grain, (tall, wide)) - np.linspace(0.3, -0.3, wide)[None] * -1
        tones[0] += 1.3
        tones[:, 0] += 0.9
        tones[-1] = 1.3
        tones[:, -1] = 1.0
        if self.random.random() < 0.5 and wide > 4:
            tones[0, -1 if self.random.random() < 0.6 else 0] = np.nan
        self.tones[top:top + tall, left:left + wide] = tones

        return self

    def course(self, left, right, top, tall, sizes=(12, 20), base=3.6):
        while left < right:
            wide = min(int(self.random.integers(*sizes)), right - left)
            wide = right - left if right - left - wide < 6 else wide
            self.block(left, top, wide, tall, base)
            left += wide

        return self

    def pillar(self, middle, top, foot, snapped=False):
        """A square pillar on a base of two steps, with a capital unless it is `snapped`."""
        height = foot - top
        joint = top + int(height * self.random.uniform(0.4, 0.6))
        self.block(middle - 4, top, 9, joint - top, 3.4).block(middle - 4, joint, 9, foot - joint, 3.2)
        self.block(middle - 6, foot - 3, 13, 3, 3.5)
        if snapped:
            for x in range(9):
                cut = int(self.random.integers(0, 4)) + abs(x - 3) // 2
                self.tones[top:top + cut, middle - 4 + x] = np.nan
        else:
            self.block(middle - 5, top + 2, 11, 3, 3.9).block(middle - 6, top, 13, 2, 3.7)

        return self

    def shade(self, top, rows=3, by=1.4):
        for step in range(rows):
            self.tones[top + step] -= by * (1 - step / rows)

        return self

    def grown(self, spots):
        """Moss on a top, `(x, row, half its width, how far it hangs)`."""
        moss = np.full_like(self.tones, np.nan)
        for at, top, half, hangs in spots:
            for x in range(max(at - half, 0), min(at + half + 1, moss.shape[1])):
                near = 1 - abs(x - at) / (half + 1)
                long = 1 + int(round(near ** 0.7 * hangs + self.random.choice((0, 0, 1, 2)) * near))
                rows = np.arange(top - int(near > 0.55), min(top + long, moss.shape[0]))
                moss[rows, x] = 4.4 - (rows - rows[0]) * 3.2 / max(4, len(rows)) + self.random.normal(0, 0.3, len(rows))

        return moss

    def picture(self, moss=(), ramp=PAVING):
        stone, green = paint(self.tones, ramp), paint(self.grown(moss), MOSS)
        stone[green[..., 3] > 0] = green[green[..., 3] > 0]

        return Image.fromarray(stone)


# a small fern: each frond [across at its tip, rows up there]
FERN = ((-8, 3), (-6, 7), (-2, 10), (3, 9), (7, 6), (9, 2))


def ferned(picture, x, foot=0, above=11):
    """`above` more rows over the picture, and in them a fern out of the moss at column `x`."""
    pixels = np.pad(np.asarray(picture), ((above, 0), (0, 0), (0, 0)))
    for i, (across, up) in enumerate(FERN):
        for step in range(12):
            part = step / 11
            row, column = foot + above - round(up * np.sin(part * 1.9) / np.sin(1.9)), x + round(across * part)
            tone = 4 if i in (1, 2) and part > 0.3 else 3 if part > 0.35 else 2
            pixels[row, column] = (*MOSS[tone].astype(int), 255)
            if step % 2 and 0 < part < 0.95 and row + 1 < foot + above:
                pixels[row + 1, column] = (*MOSS[max(tone - 1, 0)].astype(int), 255)

    return Image.fromarray(pixels)


def crept(picture, x, long=21):
    """One creeper over the top at column `x` and down its face: a stem that wanders, its leaves in pairs."""
    pixels = np.asarray(picture).copy()
    for row in range(long):
        column = x + round(1.7 * np.sin(row / 4.2)) - (row < 3) * (3 - row)
        pixels[row, column, :3] = MOSS[1]
        if row % 3 == 1:
            for side, tone in ((-1, 4), (1, 3)):
                for step in range(1, 3 if row < long * 0.7 else 2):
                    if pixels[row, column + side * step, 3]:
                        pixels[row, column + side * step, :3] = MOSS[tone - (step == 2)]

    return Image.fromarray(pixels)


def gallery():
    """The gallery over the first terrace, 40 tall to its roof slabs, which are walked on from end to end: four
    pillars, and its right end broken off just past the last of them."""
    stone = Slab(82, 42, 7)
    for middle in (10, 31, 52, 72):
        stone.pillar(middle, 10, 40)
    stone.course(3, 79, 7, 4, (16, 26), 3.0).course(0, 81, 0, 7, (12, 21), 3.9)
    stone.shade(11, 4)
    for row, gone in enumerate((1, 1, 2, 4, 3, 5, 6, 6, 5, 7, 7)):
        stone.tones[row, 82 - gone:] = np.nan
        stone.tones[row, 81 - gone] = 4.8 if row < 7 else 2.4
    ground = np.asarray(ferned(stone.picture(((27, 0, 9, 6), (66, 0, 3, 2))), 24)).copy()
    ground[51:] = 0
    under = ground[50, :, 3] > 0
    ground[51, under], ground[52, under] = (32, 21, 21, 150), (32, 21, 21, 80)

    return Image.fromarray(ground)


PETAL = ('...##...', '..#..#..', '.#....#.', '#..##..#', '..#..#..', '.#....#.')


def petals(slab, left, right, top, base=4.2):
    """A row of lotus petals cut into a course of stone."""
    for x in range(left, right):
        for row, line in enumerate(PETAL):
            deep = line[(x - left) % 8] == '#'
            slab.tones[top + row, x] = (1.6 if deep else base + 0.5 - row * 0.12) + slab.random.normal(0, 0.15)


def moulded(slab, left, right, top):
    """A round moulding between two fillets run along a stone, worn flat in one place."""
    rows = np.array((1.5, 4.5, 4.7, 4.0, 3.2, 1.9, 1.2, 3.9))
    slab.tones[top:top + len(rows), left:right] = rows[:, None] + slab.random.normal(0, 0.14, (len(rows), right - left))
    worn = slice(left + (right - left) * 3 // 5, left + (right - left) * 3 // 5 + 7)
    slab.tones[top + 1:top + 6, worn] = 3.4 + slab.random.normal(0, 0.2, (5, 7))


LINTEL_AT = 43 * 16 + 8 - 1


def lintel():
    """A lintel lying where it fell, on a pier of brick laid in the world's own courses, so that it runs on
    from the terrace's wall, a blind niche in it; its long block is a plain weathered moulding: 48 across,
    32 tall."""
    slab = Slab(50, 34, 12)
    slab.course(0, 50, 0, 3, (20, 30), 4.0)
    slab.block(1, 3, 9, 10, 3.5).block(10, 3, 32, 10, 3.7).block(42, 3, 7, 10, 3.4)
    moulded(slab, 11, 41, 4)
    picture = np.asarray(crept(slab.picture(((6, 0, 3, 2),)), 38)).copy()
    brick = Wall(LINTEL_AT, LINTEL_AT + 50, [(-99, 67)], foot=48, seed=12)
    piers = brick.picture()
    laid = np.asarray(piers)[-19:].copy()
    laid[:3, :, :3] = laid[:3, :, :3] * 0.6
    picture[13:32, 4:46] = laid[:, 4:46]
    picture[13:32, 4, :3] = np.minimum(picture[13:32, 4, :3].astype(int) + 40, 235)
    picture[13:32, 45, :3] = picture[13:32, 45, :3] // 2
    niche(picture, 19, 17)
    picture[32, 4:46], picture[33, 4:46] = (32, 21, 21, 150), (32, 21, 21, 80)

    return Image.fromarray(picture)


def niche(picture, left, top, wide=12, tall=11):
    """A blind niche: a thin sandstone frame and a sill that stands out, brick in its shade, moss in its
    corner and a damp streak from the sill."""
    box = np.s_[top:top + tall, left:left + wide]
    rows, columns = np.mgrid[0:tall, 0:wide]
    shade = np.clip(np.maximum(1 - rows / 5, 1 - columns / 4) * 0.6, 0.3, 0.6)[..., None]
    picture[box][..., :3] = picture[box][..., :3] * (1 - shade) + np.array(DEEP) * shade
    picture[top - 1, left - 1:left + wide + 1, :3] = PAVING[3]
    picture[top:top + tall, left - 1, :3], picture[top:top + tall, left + wide, :3] = PAVING[2], PAVING[4]
    sill = top + tall
    picture[sill, left - 2:left + wide + 2, :3], picture[sill + 1, left - 2:left + wide + 2, :3] = PAVING[5], PAVING[3]
    picture[sill + 2, left - 1:left + wide + 2, :3] = picture[sill + 2, left - 1:left + wide + 2, :3] // 2
    for x, tones in ((left, (3, 2)), (left + 1, (4, 3, 2)), (left + 2, (3, 2)), (left + 3, (2,))):
        for up, tone in enumerate(reversed(tones)):
            picture[sill - 1 - up, x, :3] = MOSS[tone]


# the joints of the two jambs' stones, by row, and the chips out of their corners: [row, x, wide, tall]
JOINTS = ((0, (36, 63)), (1, (28, 52, 74)))
CHIPS = ((35, 0, 2, 2), (62, 8, 3, 1), (81, 0, 2, 3))


def dressed(pixels, wide):
    """The jambs in the sandstone of the lintel over them and not in a plank's brown, each of two or three
    stones, their corners chipped."""
    solid = pixels[..., 3] == 255
    solid[:14] = False
    light = pixels[..., :3].astype(float) @ np.array([0.3, 0.59, 0.11])
    low, high = np.percentile(light[solid], (3, 97))
    grain = np.random.default_rng(9).normal(0, 0.09, light.shape)
    steps = np.clip(np.round((light - low) / (high - low) * 4.4 + 0.9 + grain), 0, 6).astype(int)
    pixels[solid, :3] = WARM_STONE[steps[solid]]
    for side, rows in JOINTS:
        span = np.s_[:wide // 2] if side == 0 else np.s_[wide // 2:]
        for row in rows:
            line = solid[row, span]
            pixels[row, span][line, :3] = WARM_STONE[1]
            line = solid[row + 1, span] & (steps[row + 1, span] > 2)
            pixels[row + 1, span][line, :3] = WARM_STONE[4]
    for row, x, across, tall in CHIPS:
        pixels[row:row + tall, x:x + across] = 0


def frame():
    """The doorway that has lost its wall: under a plain lintel whose right corner has broken off, its two
    jambs, the moulding on them worn; moss where the rain stands."""
    door = toned(piece('door-frame', 290), 'terrace')
    pixels = np.asarray(door).copy()
    wide = door.width
    jamb = pixels[14:, :wide // 2].copy()
    pixels[14:, wide - wide // 2:] = jamb[:, ::-1]
    dressed(pixels, wide)
    pixels[14:, wide - 14:, :3] = (pixels[14:, wide - 14:, :3] * 0.84).astype(np.uint8)
    slab = Slab(wide, 16, 5, grain=0.2)
    slab.course(0, wide, 0, 3, (18, 30), 4.4).course(1, wide - 1, 3, 9, (24, 40), 3.6)
    slab.tones[9, 1:wide - 1], slab.tones[10, 1:wide - 1] = 4.4, 1.9
    for row, gone in enumerate((9, 8, 8, 6, 5, 5, 3, 2)):
        slab.tones[row, wide - gone:] = np.nan
        slab.tones[row, wide - gone - 1] = 4.9 if row % 3 else 2.2
    moss = ((7, 0, 6, 3), (wide - 14, 0, 4, 4))
    laid = np.asarray(slab.picture(moss, ramp=WARM_STONE))
    pixels[:12] = laid[:12]
    out = np.pad(pixels, ((0, 2), (0, 0), (0, 0)))
    foot = out[-3, :, 3] > 0
    out[-2, foot], out[-1, foot] = (32, 21, 21, 150), (32, 21, 21, 80)

    return Image.fromarray(out)


def toward(pixels, colour, share):
    pixels[..., :3] += (np.array(colour, float) - pixels[..., :3]) * share

    return pixels


def at(block):
    return block * 16 + 8


STONES = {
    'gallery': gallery,
    'lintel': lintel,
    'frame': frame,
}
