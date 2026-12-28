"""What the water does where something touches it, falls into it or grows out of it (the way is
Neak Pean's np_water_marks.py, the colours ours). The row named lies on the waterline as the engine
lays the picture (`LINES` in water-art.js, `CLEAR_LINES` in clear-art.js).

    ring-0..3        42 x 7    a flat ring that spreads and thins out; row 1
    wade-0..3        44 x 9    the water round legs that stand; row 3
    wake-0..3        56 x 12   a wader going right; row 6
    splash-s-0..4    18 x 12   a drop goes in, once; the last row
    splash-l-0..4    52 x 38   a body goes in, once; the last row
    flood-lap-0..3   14 x 6    froth against a wall to its right; row 3
    flood-surge-0..3 150 x 24  a long low swell that tells a rise; row 18
    rush-0..3        256 x 22  wavelets that run where water runs down; row 18
    flood-wet        512 x 10  the dark wet foot of a wall
    flood-mirror     512 x 15  what is taken away of a reflection (its alpha only)
    flood-near-0..3  512 x 40  the water nearest the viewer
    reeds-0..3       512 x 44  clumps of reeds, almost silhouettes
    weir-0           8 x 32    a thin fall, repeated downward
    weir-lip-0..3    16 x 12   the water bending over its wall; row 6
    weir-foam-0..3   36 x 12   where it lands; row 9
"""
import numpy as np

from bc_water_tools import FRAMES, LOOKS, WHITE, long_runs, looped, picture, wavy

# falling and broken water, from its thin film to its white
SPILL = [(92, 160, 144), (128, 186, 164), (176, 214, 188), (216, 234, 210), WHITE]
WET = (26, 48, 48)
REED = [(26, 48, 44), (44, 70, 50), (78, 96, 58), (130, 136, 74)]
PLUME = [(112, 84, 46), (158, 124, 70), (202, 172, 108)]
# (middle, blades, how tall, plumes) of the clumps along the strip
CLUMPS = [(34, 9, 30, 2), (58, 6, 20, 0), (168, 8, 26, 1), (292, 11, 34, 3), (318, 7, 22, 0), (430, 8, 24, 1)]


def turn_at(frame):
    return 2 * np.pi * frame / FRAMES


def dot(out, x, y, tone, alpha=255):
    row, column = round(y), round(x)
    if 0 <= row < out.shape[0] and 0 <= column < out.shape[1]:
        out[row, column] = (*tone, alpha)


def ring(frame):
    """Its far side one row up and grey, its near side one or two down and bright, torn as it goes."""
    out = np.zeros((7, 42, 4))
    half, alpha, gap = [(4, 255, -9), (9, 240, -0.9), (15, 200, -0.35), (20, 120, 0.05)][frame]
    torn = wavy((1, 72), 6, 1, 40)[0]
    lift = 0.6 if half < 6 else 1.3
    for i in range(720):
        angle = i * np.pi / 360
        if torn[i // 10] >= gap:
            side = np.sin(angle)
            tone = WHITE if side > 0.3 else SPILL[2]
            dot(out, 20.5 + half * np.cos(angle), 1.3 + lift * side, tone, alpha)

    return picture(out)


def wade(frame):
    out = np.zeros((9, 44, 4))
    breath = np.sin(turn_at(frame))
    for reach, row, tone, alpha in ((8 + breath, 3, WHITE, 255), (13 + 2 * breath, 4, SPILL[3], 200),
                                    (19 + breath, 5, SPILL[2], 110)):
        for x in range(44):
            away = abs(x - 21.5) / reach
            if 0.5 < away <= 1 and (x * 7 + frame * 3 + row * 5) % 11 > 3:
                dot(out, x, row - (away < 0.72 and row == 3), tone, alpha)

    return picture(out)


def wake(frame):
    """A low smooth bow wave ahead of the legs; behind them dashes that fall back and thin out."""
    out = np.zeros((12, 56, 4))
    crest = [0, 1, 2, 2, 3, 2, 2, 1, 0]
    for i, up in enumerate(crest):
        x = 44 + i
        for row in range(up + 1):
            tone, alpha = (WHITE, 255) if row == up else (SPILL[2 if row else 1], 200)
            dot(out, x, 6 - row, tone, alpha)

    dot(out, 50 + frame % 2, 2 - frame % 2, SPILL[3], 220)
    for i in range(9):
        age = ((i / 9) + frame / FRAMES / 3) % 1
        x, row = 43 - age * 40, 6 + (i % 3)
        for step in range(round(7 - 4 * age)):
            tone = WHITE if age < 0.4 and row == 6 else SPILL[3 if age < 0.6 else 2]
            dot(out, x - step, row, tone, 235 if age < 0.4 else 150 if age < 0.7 else 90)

    return picture(out)


# how high the crown stands in each frame, and from where up it has already torn off the water
RISES = [(0.42, 0.0), (0.86, 0.0), (1.0, 0.24), (0.88, 0.56), (0.64, 0.86)]


def splash(width, height, frame, seed):
    """Tongues of clear water thrown up and out of the line, white at their tips; they stretch, tear
    off from below and fall back as drops."""
    out = np.zeros((height, width, 4))
    rng = np.random.default_rng(seed)
    high, torn = RISES[frame]
    count = max(5, width // 6)
    for i in sorted(range(count), key=lambda one: abs(one - count / 2)):
        aim = (i + 0.5) / count * 2 - 1 + rng.uniform(-0.12, 0.12)
        reach = (height - 1) * high * rng.uniform(0.6, 1) * (1 - 0.36 * abs(aim))
        lay_tongue(out, aim, reach, torn + rng.uniform(-0.1, 0.1), frame)

    away = np.abs(np.arange(width) - (width - 1) / 2) / (width / 2)
    lie = wavy((1, width), 5, 1, seed + 20 + frame)[0]
    foot = long_runs(lie > (-0.4 if frame < 3 else 0.3), 3)[0] & (away < 0.45 + 0.13 * frame)
    out[height - 1, foot & (out[height - 1, :, 3] == 0)] = (*SPILL[3], 230)

    return picture(out)


def lay_tongue(out, aim, reach, torn, frame):
    height, width = out.shape[:2]
    middle, spread = (width - 1) / 2, width * (0.2 + 0.055 * frame)
    steps = max(round(reach * 1.6), 3)
    for step in range(steps + 1):
        share = step / steps
        if share < torn or (frame > 1 and 0.7 < share < 0.86):
            continue

        x = middle + aim * width * 0.12 + aim * spread * share**1.5
        y = height - 1 - reach * (1 - (1 - share) ** 1.7) * (1 - 0.12 * frame * share * abs(aim))
        thick = max(1, round((width / 15 + 1) * (1 - share) ** 0.8 * (1 - 0.14 * frame)))
        for wide in range(thick):
            tone = 4 if share > 0.72 or wide < thick * 0.4 else 3 if wide < thick - 1 else 1
            dot(out, x - thick / 2 + wide + 0.5, y, SPILL[tone], 255 if tone > 1 else 210)


def lap(frame):
    out = np.zeros((6, 14, 4))
    reach = [6, 9, 11, 8][frame]
    for step in range(reach):
        x, up = 13 - step, 1 if step < 2 + frame % 2 else 0
        out[3 - up, x] = (*WHITE, 255)
        out[4 - up, x] = (*SPILL[2], 200 if step < reach * 0.6 else 110)

    return picture(out)


def surge(frame):
    out = np.zeros((24, 150, 4))
    for i, (x, tall, wide) in enumerate([(128, 7, 17), (76, 4, 22), (34, 2, 18)]):
        lift = tall + (0.6 if (frame + i) % 2 else 0)
        for column in range(150):
            away = (column - x) / wide
            up = round(lift * np.exp(-(away**2) * (2.6 if away > 0 else 1.0)))
            for row in range(up):
                tone, alpha = (WHITE, 255) if row == up - 1 else (SPILL[1], 170) if row == up - 2 else (SPILL[0], 130)
                out[17 - row, column] = (*tone, alpha)

    return picture(out)


def rush(frame, pitch=32):
    """Every wavelet runs on to where the next one stood in the loop's four frames."""
    out = np.zeros((22, 256, 4))
    talls = [4, 6, 3, 5, 4, 6, 5, 3]
    for i, tall in enumerate(talls):
        share = frame / FRAMES
        x = i * pitch - pitch * share
        high = tall + (talls[i - 1] - tall) * share
        for step in range(pitch - 6):
            up = round(high * (np.sin(min(step / 5, 1) * np.pi / 2) if step < 5 else (1 - (step - 5) / (pitch - 11)) ** 1.3))
            column = int(x + step) % 256
            for row in range(up + 1):
                top = row == up
                tone = WHITE if top and step < 13 else SPILL[2 if top else 0]
                out[18 - row, column] = (*tone, 255 if top else 150)

    return picture(out)


def wet(width=512, height=10):
    """Dark where the water has just been, its edge the ragged one a ripple leaves."""
    out = np.zeros((height, width, 4))
    out[..., :3] = WET
    up = height - 1 - np.arange(height)[:, None]
    reach = np.round(3.6 + wavy((1, width), 18, 1, 7) * 1.8 + wavy((1, width), 7, 1, 8) * 0.8)
    out[..., 3] = np.where(up < reach, np.interp(up, [0, 2, 5, 9], [128, 104, 72, 48]), 0)

    return picture(out)


def strokes(height, seed, width=512):
    """Level strokes of 3 to 12 px, close together under the line, fewer and shorter the farther down, and
    never one over another, so what they show makes no column and no checks."""
    rng = np.random.default_rng(seed)
    shown = np.zeros((height, width), bool)
    for row in range(height):
        down = row / (height - 1)
        cover, longest = np.interp(down, [0, 0.35, 1], [0.72, 0.36, 0.08]), round(12 - 7 * down)
        x = int(rng.integers(12))
        while x < width - 3:
            wide = int(rng.integers(3, longest + 1))
            shown[row, x : x + wide] = True
            x += wide + max(2, round(wide * (1 / cover - 1) * rng.uniform(0.5, 1.6)))

    return shown


def mirror(height=15):
    shown = strokes(height, 31)
    left = np.interp(np.arange(height)[:, None], [0, 4, 9, 14], [255, 225, 160, 90]) * shown

    return picture(np.dstack([np.full((*shown.shape, 3), 255), 255 - left]))


def near(frame, width=512, height=40):
    """No line and no wall of water: a soft dark tint that thickens to the foot of the screen, with a
    few long strokes of light in it."""
    out = np.zeros((height, width, 4))
    tint = LOOKS['causeway']['tint'][3]
    lie = wavy((height, width), 80, 5, 71) * 0.5 + 0.1 * np.sin(turn_at(frame) + wavy((height, width), 60, 6, 72) * 4)
    tone = np.interp(np.arange(height)[:, None], [0, 8, 24, 39], [-0.8, 0.5, 2, 3]) + lie
    out[..., :3] = tint
    out[..., 3] = np.array([0, 34, 62, 92])[np.clip(np.round(tone), 0, 3).astype(int)]
    light = long_runs(looped((height, width), 30, 0.8, 75, frame / FRAMES) > 1.25, 6)
    light[:6] = False
    out[light] = (*SPILL[1], 90)

    return picture(out)


def blade(pixels, root, tip, frame, tones):
    """One leaf from the root's row up to its tip, thick at the foot, its tip nodding a little."""
    foot_x, foot_y = root
    tip_x, tip_y, when = tip
    nod = np.sin(turn_at(frame) + when) * 0.8
    steps = max(foot_y - tip_y, 1)
    last = foot_x
    for step in range(steps + 1):
        share = step / steps
        x = round(foot_x + (tip_x - foot_x) * share**2.1 + nod * share**2)
        for column in range(min(last, x), max(last, x) + (2 if share < 0.45 else 1)):
            pixels[foot_y - step, column % pixels.shape[1]] = (*tones[1 if column > x else 0], 255)

        last = x + np.sign(last - x)

    return round(tip_x + nod), tip_y


def clump(pixels, spot, frame, seed):
    middle, blades, tall, plumes = spot
    rng = np.random.default_rng(seed)
    foot = pixels.shape[0] - 1
    for i in range(blades):
        lean = (i - (blades - 1) / 2) / blades * 2
        reach = tall * (1 - 0.45 * abs(lean)) * rng.uniform(0.75, 1)
        tip = (middle + lean * tall * 0.55 + rng.uniform(-2, 2), round(foot - reach), rng.uniform(0, 2))
        blade(pixels, (middle + round(lean * 4), foot), tip, frame, (REED[1 + (i % 3 == 0)], REED[0]))

    for i in range(plumes):
        tip = (middle + (i - 0.8) * 7, foot - tall + i * 5, i * 0.7)
        x, y = blade(pixels, (middle + i * 3 - 2, foot), tip, frame, (REED[3], REED[1]))
        for row, (left, right) in enumerate([(0, 1), (-1, 1), (-1, 1), (-1, 2), (0, 1), (0, 1)]):
            for column in range(left, right):
                tone = PLUME[2] if column == left else PLUME[1 if row < 4 else 0]
                pixels[max(y + row - 2, 0), (x + column) % pixels.shape[1]] = (*tone, 255)


def reeds(frame, width=512, height=44):
    pixels = np.zeros((height, width, 4))
    for i, spot in enumerate(CLUMPS):
        clump(pixels, spot, frame, 50 + i)

    return picture(pixels)


# one row of the fall across: a film at the wall's side, threads of white, a lit outer edge
THREADS = [0, 2, 3, 4, 2, 4, 3, 1]


def weir(width=8, height=32):
    out = np.zeros((height, width, 4))
    lie = wavy((height, width), 1.2, 9, 61)
    for x in range(width):
        tone = np.clip(np.round(THREADS[x] + lie[:, x] * 1.1), 0, 4).astype(int)
        out[:, x, :3] = np.array(SPILL)[tone]
        out[:, x, 3] = np.where(tone < 2, 170, 235)

    return picture(out)


def lip(frame, inside=8, width=16, height=12):
    """The face thins toward the wall's edge and bends over it in one smooth white shoulder."""
    out = np.zeros((height, width, 4))
    for x in range(width):
        ahead = x - inside
        top = 5 if ahead < -3 else 6 if ahead < 2 else 6 + round(((ahead - 1) / 6) ** 2 * 5)
        for row in range(top, height if ahead >= 0 else min(top + 3, height)):
            under = row - top
            tone = 4 if under == 0 else 3 if under == 1 else THREADS[max(ahead, 0)]
            shift = (x + row + frame * 2) % 7 == 0 and under > 0
            out[row, x] = (*SPILL[2 if shift else tone], 255 if under < 2 else 235)

    return picture(out)


def foam(frame, width=36, height=12, line=9):
    """A low heap of round white heads that rise and burst in turn, and froth pushed out level."""
    out = np.zeros((height, width, 4))
    rng = np.random.default_rng(64)
    for _ in range(17):
        away, life = rng.normal(0, 0.27), np.sin(np.pi * ((rng.random() + frame / FRAMES) % 1))
        up = 5 * max(1 - abs(away) * 1.6, 0) * rng.random() ** 1.3
        x, y, reach = (width - 1) / 2 * (1 + away), line - up * (0.7 + 0.3 * life), 0.7 + 1.5 * life
        for row in range(height):
            for column in range(width):
                aside, down = column - x, row - y
                if aside**2 + down**2 <= reach**2 and row <= line:
                    out[row, column] = (*SPILL[4 if down < 0.4 else 3], 255)

    across = np.abs(np.arange(width) - (width - 1) / 2) / (width / 2)
    for row, reach, tone, alpha in ((line, 0.95, WHITE, 255), (line + 1, 0.75, SPILL[2], 190), (line + 2, 0.5, SPILL[1], 120)):
        lie = looped((1, width), 5, 1, 66 + row, frame / FRAMES)[0]
        lit = long_runs(lie > across * 1.2 - 0.8, 3)[0] & (across < reach) & (out[row, :, 3] == 0)
        out[row, lit] = (*tone, alpha)

    return picture(out)


def build():
    out = {'flood-wet': wet(), 'flood-mirror': mirror(), 'weir-0': weir()}
    for frame in range(5):
        out[f'splash-s-{frame}'] = splash(18, 12, frame, 23)
        out[f'splash-l-{frame}'] = splash(52, 38, frame, 25)

    kinds = {'ring': ring, 'wade': wade, 'wake': wake, 'flood-lap': lap, 'flood-surge': surge, 'rush': rush,
             'flood-near': near, 'reeds': reeds, 'weir-lip': lip, 'weir-foam': foam}
    for frame in range(FRAMES):
        out.update({f'{name}-{frame}': draw(frame) for name, draw in kinds.items()})

    return out


