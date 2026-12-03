"""Build the Crocodile King's grid sheet from the round 6 poses.

    python3 tools/croc_king_sheet.py

reads the keyed poses in concepts/stages/tonle-sap/game-size/r6/ and writes
apps/web/games/steel-and-dust/assets/sprites/enemies/croc-king.png, one row per strip in the
order src/data/enemies/enemy-sprites.js lists them; tools/pack_enemy_sheets.py then packs it.

Krea painted seven poses of one crocodile: standing, two crawl steps, the tail raised, the jaws
wide and snapped shut, and on his back. The snapped-shut one came out a smaller crocodile, so the
snap is his standing pose, its jaws shut, thrown forward. Every frame is one of them, as painted or moved a little:
lifted a pixel for a step, stretched a row for a breath, pushed back for a recoil, or squashed flat
as he turns over in a roll. The poses painted from short prompts came out a brighter green: they
take the standing pose's colours.
"""
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tonle_sap_scene_fixes import in_palette, palette_of  # noqa: E402
from tonle_sap_sprites import outlined, save, trimmed  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
POSES = ROOT / 'concepts/stages/tonle-sap/game-size/r6'
OUT = ROOT / 'apps/web/games/steel-and-dust/assets/sprites/enemies/croc-king.png'
# his feet on row FEET_Y of the cell, his body centred on FEET_X; the sheet is drawn half as fine
# again as the fighters' (`density` 1.5 in enemy-sprites.js), so the poses keep the eye, teeth and
# scale rows they were painted with, 360 px from snout to tail tip, 120 world px at scale 1
CELL = (384, 168)
FEET_X, FEET_Y = 192, 162
DENSITY = 1.5
POSE_FILES = {
    'stand': 'r6-croc-stand',
    'stepA': 'r6-croc-crawl-a',
    'stepB': 'r6-croc-crawl-b',
    'tail': 'r6-croc-tail-1',
    'jawsOpen': 'r6-croc-bite-open-m-s2641',
    'onBack': 'r6-croc-ko-back-s2633',
}
BRIGHTER = {'jawsOpen', 'onBack'}
# the anklets' gold, which Krea dropped here and there on the tail's tip as well
STRAY_GOLD_SHARE = 0.25


def load_poses():
    poses = {name: Image.open(POSES / f'{file}.png').convert('RGBA') for name, file in POSE_FILES.items()}
    palette = palette_of(poses['stand'])
    for name in BRIGHTER:
        poses[name] = in_palette(poses[name], palette)

    return {name: outlined(without_stray_gold(trimmed(pose))) for name, pose in poses.items()}


def is_gold(pixel):
    red, green, blue, alpha = pixel
    return alpha and red > 170 and green > 110 and blue < 90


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
    cell.alpha_composite(body, (FEET_X - body.width // 2 - back, FEET_Y + 1 - body.height - up))

    return cell


def strips(poses):
    stand, step_a, step_b = poses['stand'], poses['stepA'], poses['stepB']
    jaws_open, on_back, tail = poses['jawsOpen'], poses['onBack'], poses['tail']
    crawl = [frame(step_a), frame(step_a, up=1), frame(stand), frame(stand, up=1),
             frame(step_b), frame(step_b, up=1), frame(stand), frame(stand, up=1)]
    # the snap: his standing pose has its jaws shut, thrown forward past where he stands
    snap = [frame(stand, back=-4), frame(stand, back=-2)]

    return [
        [frame(stand), frame(stand, rows=1), frame(stand, rows=2), frame(stand, rows=1)],
        crawl,
        [frame(stand), frame(stand), frame(jaws_open, back=2), frame(jaws_open, back=3), frame(jaws_open),
         *snap, frame(stand), frame(stand)],
        [frame(stand, back=3, flat=0.92), frame(stand, back=2), frame(stand, back=1), frame(stand)],
        # thrown and falling he stays whole, turning over onto his back as he rises; frame 2 is the
        # one a knocked-out bounce rises on, so it is his back too, or he would flip upright mid-bounce
        [frame(stand), frame(stand, back=3), frame(on_back, up=2), frame(on_back, up=2), frame(on_back),
         frame(on_back), frame(on_back), frame(on_back, up=-1), frame(on_back, up=-1)],
        [frame(stand), frame(step_a), frame(step_a, back=3), frame(jaws_open, back=3), frame(jaws_open, back=2),
         frame(stand, back=-6), frame(stand, back=-3), frame(stand), frame(stand)],
        crawl,
        [frame(stand), frame(stand, back=2), frame(jaws_open, back=3), frame(jaws_open, back=3),
         frame(jaws_open), frame(jaws_open, up=1), frame(jaws_open), frame(jaws_open, up=1),
         frame(stand, back=-2), frame(stand)],
        [frame(stand), frame(stand, flat=0.94), frame(tail), frame(tail, up=1), frame(tail),
         frame(tail), frame(stand), frame(stand)],
        [frame(stand, flat=0.95), frame(stand), frame(stand, flat=0.95), frame(stand),
         frame(stand, flat=0.95), frame(stand)],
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


def build():
    rows = strips(load_poses())
    width, height = CELL
    sheet = Image.new('RGBA', (width * max(len(row) for row in rows), height * len(rows)))
    for y, row in enumerate(rows):
        for x, cell in enumerate(row):
            sheet.alpha_composite(cell, (x * width, y * height))

    save(sheet, OUT, 48, 6, 0.45, lambda out: despeckled(out, passes=1))


if __name__ == '__main__':
    build()
