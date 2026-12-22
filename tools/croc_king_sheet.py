"""Build the Crocodile King's grid sheet from the round 6, 7 and 8 poses.

    python3 tools/croc_king_sheet.py

reads the keyed poses in concepts/stages/tonle-sap/game-size/r6/, r7/ and r8/ and writes
apps/web/games/steel-and-dust-2/assets/sprites/enemies/croc-king.png, one row per strip in the
order src/data/enemies/enemy-sprites.js lists them; tools/pack_enemy_sheets.py then packs it.

Round 6 gave him on his back; round 7 painted the moves themselves: his bite with his bands and the
pale rim on his scutes, the jaws rush's strides, the tail whip's beats, two flinches and three
dazes; round 8 painted his standing pose, two crawl steps, the rush's first stride and the whip's
first beat again without the anklet the others never wore. Every frame is one of them, as painted
or moved a little: lifted a pixel for a step, stretched a row for a breath, pushed back for a
recoil, or squashed flat as he turns over in a roll; the snap is his standing pose, its jaws shut,
thrown forward.
"""
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tonle_sap_scene_fixes import in_palette, palette_of  # noqa: E402
from tonle_sap_sprites import outlined, save, trimmed  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
POSES = ROOT / 'concepts/stages/tonle-sap/game-size'
OUT = ROOT / 'apps/web/games/steel-and-dust-2/assets/sprites/enemies/croc-king.png'
# his feet on row FEET_Y of the cell, his body centred on FEET_X; the sheet is drawn half as fine
# again as the fighters' (`density` 1.5 in enemy-sprites.js), so the poses keep the eye, teeth and
# scale rows they were painted with, 360 px from snout to tail tip, 120 world px at scale 1; a
# cell is wide enough for the whip's tail and the flinch's, set back by his front band, to keep
# clear of its edge
CELL = (404, 168)
FEET_X, FEET_Y = 202, 162
DENSITY = 1.5
CELL_MARGIN = 2
POSE_FILES = {
    'stand': 'r8/r8-croc-stand',
    'stepA': 'r8/r8-croc-crawl-a',
    'stepB': 'r8/r8-croc-crawl-b',
    'onBack': 'r6/r6-croc-ko-back-s2633',
    'jawsOpen': 'r7/r7-croc-bite-open',
    'rushA': 'r8/r8b-croc-rush-a-s2633',
    **{f'rush{beat}': f'r7/r7-croc-rush-{beat.lower()}' for beat in 'BCD'},
    'whipA': 'r8/r8-croc-whip-a',
    'whipB': 'r7/r7-croc-whip-b',
    'whipC': 'r7/r7-croc-whip-c-sting',
    'whipD': 'r7/r7-croc-whip-d',
    'hurtA': 'r7/r7-croc-hurt-a',
    'hurtB': 'r7/r7-croc-hurt-b',
    **{f'dazed{beat}': f'r7/r7-croc-dazed-{beat.lower()}' for beat in 'ABC'},
}
# round 6's standing pose, which the game showed first, keeps the sheet's colours: every pose, its
# own standing pose too, is folded to them, as the rounds after it each painted him a little
# greener or browner
PALETTE = 'r6/r6-croc-stand'
# a raised tail or a thrown-back head changes his outline but not where he stands: these are set by
# the gold band on his near front wrist, as the standing pose's is, not by their outline's middle
BY_FRONT_BAND = {name for name in POSE_FILES if name[:4] in ('whip', 'hurt', 'daze')}
# the anklets' gold, which Krea dropped here and there on the tail's tip as well
STRAY_GOLD_SHARE = 0.25
# columns of gold this close together are one band
GOLD_GAP = 4
GOLD_SATURATION = 130
# Krea lit the inside of some open mouths a pale salmon, which the sheet's fold to its 48 colours
# turned gold, so his jaws flashed gold as he rushed: in the head, the front quarter of a pose, it is
# shaded with the dark reds round 8's rush lines its mouth with, the lighter salmon the lighter red.
# They are put in after the fold, each as the folded colour nearest it: lined before it, the mouths
# pulled the fold's 48 colours, and with them the rest of him, off the ones he was drawn in
MOUTH_REDS = ((95, 26, 11, 255), (122, 28, 0, 255), (137, 44, 25, 255), (149, 70, 36, 255))
HEAD_SHARE = 0.75
MOUTH_RIM = 2
SALMON = {'red': 170, 'warmth': 50, 'blue': 50}


def load_poses(lined):
    poses = {name: Image.open(POSES / f'{file}.png').convert('RGBA') for name, file in POSE_FILES.items()}
    palette = palette_of(Image.open(POSES / f'{PALETTE}.png').convert('RGBA'))
    poses = {name: in_palette(pose, palette) for name, pose in poses.items()}

    poses = {name: trimmed(pose) for name, pose in poses.items()}
    poses = {name: mouth_lined(pose) if lined else pose for name, pose in poses.items()}
    poses = {name: outlined(without_stray_gold(pose)) for name, pose in poses.items()}

    return anchored_by_front_band(poses)


def anchored_by_front_band(poses):
    stand = poses['stand']
    stand_band = front_band(stand)
    for name, pose in poses.items():
        band = front_band(pose) if name in BY_FRONT_BAND else None
        pose.info['anchor'] = pose.width // 2 if band is None else band - stand_band + stand.width // 2

    return poses


def front_band(pose):
    # the gold on his near front wrist is the biggest patch of gold he wears: the hind anklet and
    # the glints on his claws are smaller, and would pull a plain mean of his gold off the wrist
    xs = sorted(x for x in range(pose.width) for y in range(pose.height) if is_gold(pose.getpixel((x, y))))
    patches = []
    for x in xs:
        if patches and x - patches[-1][-1] <= GOLD_GAP:
            patches[-1].append(x)
        else:
            patches.append([x])

    band = max(patches, key=len, default=None)

    return round(sum(band) / len(band)) if band else None


def is_gold(pixel):
    # his bands are a saturated gold; the tan of his belly and lit scales is as bright but far greyer
    red, green, blue, alpha = pixel
    return alpha and red > 170 and green > 110 and red - blue > GOLD_SATURATION


def is_salmon(pixel):
    red, green, blue, alpha = pixel
    return alpha and red > SALMON['red'] and red - green > SALMON['warmth'] and blue >= SALMON['blue']


def mouth_lined(pose):
    out = pose.copy()
    lightest, darkest = 240 * 3, 190 * 3
    for x in range(round(pose.width * HEAD_SHARE), pose.width):
        for y in range(pose.height):
            pixel = pose.getpixel((x, y))
            if is_salmon(pixel):
                share = min(max((sum(pixel[:3]) - darkest) / (lightest - darkest), 0), 1)
                out.putpixel((x, y), MOUTH_REDS[min(len(MOUTH_REDS) - 1, int(share * len(MOUTH_REDS)))])

    return out


def without_stray_gold(pose):
    out = pose.copy()
    for x in range(round(pose.width * STRAY_GOLD_SHARE)):
        for y in range(1, pose.height - 1):
            if is_gold(pose.getpixel((x, y))):
                near = [pose.getpixel((x + dx, y + dy)) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                        if 0 <= x + dx < pose.width]
                plain = [pixel for pixel in near if pixel[3] and not is_gold(pixel)]
                out.putpixel((x, y), max(set(plain), key=plain.count) if plain else (0, 0, 0, 0))

    return out


def frame(pose, back=0, up=0, rows=0, flat=1.0):
    # `back` pushes him toward his tail, `up` lifts him, `rows` stretches him taller by that many
    # rows, each in the fighters' sheet pixels, and `flat` squashes him to that share of his height,
    # his feet staying on their row
    back, up, rows = (round(amount * DENSITY) for amount in (back, up, rows))
    height = max(1, round(pose.height * flat) + rows)
    body = pose if height == pose.height else pose.resize((pose.width, height), Image.Resampling.NEAREST)
    cell = Image.new('RGBA', CELL)
    # set by its band, a short pose (his head thrown up) would run his tail off the cell: it keeps a
    # margin inside instead
    left = min(max(CELL_MARGIN, FEET_X - pose.info['anchor'] - back), CELL[0] - CELL_MARGIN - body.width)
    cell.alpha_composite(body, (left, FEET_Y + 1 - body.height - up))

    return cell


def strips(poses):
    stand, step_a, step_b = poses['stand'], poses['stepA'], poses['stepB']
    jaws_open, on_back = poses['jawsOpen'], poses['onBack']
    rush = [frame(poses[f'rush{beat}']) for beat in 'ABCD']
    whip_a, whip_b, whip_c, whip_d = (frame(poses[f'whip{beat}']) for beat in 'ABCD')
    hurt_a, hurt_b = frame(poses['hurtA']), frame(poses['hurtB'])
    dazed_a, dazed_b, dazed_c = (frame(poses[f'dazed{beat}']) for beat in 'ABC')
    crawl = [frame(step_a), frame(step_a, up=1), frame(stand), frame(stand, up=1),
             frame(step_b), frame(step_b, up=1), frame(stand), frame(stand, up=1)]
    # the snap: his standing pose has its jaws shut, thrown forward past where he stands
    snap = [frame(stand, back=-4), frame(stand, back=-2)]

    return [
        [frame(stand), frame(stand, rows=1), frame(stand, rows=2), frame(stand, rows=1)],
        crawl,
        [frame(stand), frame(stand), frame(jaws_open, back=2), frame(jaws_open, back=3), frame(jaws_open),
         *snap, frame(stand), frame(stand)],
        [hurt_a, hurt_a, hurt_b, frame(stand)],
        # thrown and falling he stays whole, on his back from the moment he leaves the deck: frames
        # 1 to 3 are the ones a knocked-out bounce rises and falls on too, and on any other pose he
        # would flip upright mid-bounce
        [frame(stand), frame(on_back, up=2), frame(on_back, up=2), frame(on_back, up=2), frame(on_back),
         frame(on_back), frame(on_back), frame(on_back, up=-1), frame(on_back, up=-1)],
        [frame(stand), frame(step_a), frame(step_a, back=3), frame(jaws_open, back=3), frame(jaws_open, back=2),
         frame(stand, back=-6), frame(stand, back=-3), frame(stand), frame(stand)],
        crawl,
        # he gapes, then strides with his jaws wide (4-7, the loop), and snaps
        [frame(stand), frame(stand, back=2), frame(jaws_open, back=3), frame(jaws_open, back=3),
         *rush, frame(stand, back=-2), frame(stand)],
        # the tail swings up, high, over his back (4, the strike) and down
        [frame(stand), whip_a, whip_b, whip_b, whip_c, whip_c, whip_d, frame(stand)],
        [dazed_a, dazed_c, dazed_b, dazed_b, dazed_c, dazed_a],
        # the wind-up turns him only part way; flat edge-on he shows only in the roll's quick loop
        [frame(stand), frame(step_a), frame(stand, flat=0.85), frame(stand, flat=0.8),
         frame(on_back, flat=0.8), frame(on_back), frame(on_back), frame(on_back, flat=0.5), frame(stand),
         frame(stand, flat=0.5), frame(stand, flat=0.85), frame(stand)],
    ]


def despeckled(sheet, passes=2):
    # Krea's fine scales come out of the scale-down as lone pixels, speckle no pixel artist would
    # leave: a pixel unlike all four of its neighbours takes the colour most of them share
    out = sheet.copy()
    for _ in range(passes):
        pixels = out.load()
        source = out.copy().load()
        for x in range(1, out.width - 1):
            for y in range(1, out.height - 1):
                here = source[x, y]
                near = [source[x + dx, y + dy] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
                drawn = [colour for colour in near if colour[3]]
                if here[3] and len(drawn) == 4 and here not in drawn:
                    pixels[x, y] = max(set(drawn), key=drawn.count)

    return out


def sheet_of(poses):
    rows = strips(poses)
    width, height = CELL
    sheet = Image.new('RGBA', (width * max(len(row) for row in rows), height * len(rows)))
    for y, row in enumerate(rows):
        for x, cell in enumerate(row):
            sheet.alpha_composite(cell, (x * width, y * height))

    return sheet


def with_mouths(folded, plain, lined):
    out = folded.copy()
    palette = [colour for _, colour in folded.getcolors(1 << 16) if colour[3]]
    mouth = {(x, y): lined.getpixel((x, y)) for x in range(plain.width) for y in range(plain.height)
             if lined.getpixel((x, y)) != plain.getpixel((x, y)) and lined.getpixel((x, y))[3]}
    for spot, red in mouth.items():
        out.putpixel(spot, min(palette, key=lambda colour: sum((a - b) ** 2 for a, b in zip(colour, red))))

    for spot, near in mouth_rim(mouth, folded):
        out.putpixel(spot, out.getpixel(near))

    return out


def mouth_rim(mouth, folded):
    # the salmon's paler rim, too grey to pass for salmon, folds to gold as well
    for x, y in mouth:
        around = ((x + dx, y + dy) for dx in range(-MOUTH_RIM, MOUTH_RIM + 1) for dy in range(-MOUTH_RIM, MOUTH_RIM + 1))
        for spot in around:
            if spot not in mouth and 0 <= spot[0] < folded.width and 0 <= spot[1] < folded.height \
                    and is_gold(folded.getpixel(spot)):
                yield spot, (x, y)


def build():
    plain, lined = sheet_of(load_poses(lined=False)), sheet_of(load_poses(lined=True))

    save(plain, OUT, 48, 6, 0.45, lambda out: with_mouths(despeckled(out, passes=1), plain, lined))


if __name__ == '__main__':
    build()
