"""What grows on the causeway: moss that hangs over its lip, tufts, creepers, and the wet green the water leaves
on whatever stands in it."""
import numpy as np

from bm_scene_causeway_block import INK, lay

BARE = [INK[name] for name in ('stone', 'odd_stone')]
STILL = lambda share: 0


def moss(sheet, left, right, row, deep=5, ink='moss'):
    """A pad over the edge, thickest off its middle, its hem in short tongues."""
    random = sheet.random
    wide = right - left
    peak = random.uniform(0.3, 0.7)
    hem = 0
    for i in range(wide):
        across = i / max(1, wide - 1)
        swell = 1 - abs(across - peak) / max(peak, 1 - peak)
        if i % 3 == 0:
            hem = random.integers(-1, 3)

        long = max(1, round(1 + swell * deep + hem * (swell > 0.25)))
        tones = np.linspace(4.4, 1.6, long) + (0.6 if random.random() < 0.3 else 0)
        tones[-1] = 1.2 if long > 2 else tones[-1]
        lay(sheet, tones[:, None], (left + i, row - (1 if swell > 0.55 else 0)), ink)


def tuft(sheet, x, row, blades=7, tall=7, spread=6, ink='leaf', push=STILL):
    """A clump of grass: some blades stand, the outer ones bow over the edge. `push` is how far the wind has the
    part of a plant that lies so far (0 to 1) from where it grows."""
    random = sheet.random
    for _ in range(blades):
        lean = random.uniform(-1, 1)
        long = int(tall * random.uniform(0.6, 1.1))
        for step in range(long + 1):
            share = step / max(1, long)
            at = x + round(lean * spread * share ** 1.3 + lean * 2)
            up = round(long * (share - 0.75 * abs(lean) * share ** 2.4))
            sheet.put(row - up, at + push(share), 1.6 + share * 2.8 + (0.7 if lean < 0 else 0), ink)


def spill(sheet, left, right, row, long, push=STILL):
    """Grass that has grown out over an edge and hangs from it, longest a little off its middle."""
    random = sheet.random
    wide = right - left
    for i in range(wide):
        swell = 1 - abs(i / max(1, wide - 1) - 0.42) * 1.5
        reach = int(max(2, long * swell + random.integers(-2, 3)))
        for step in range(reach):
            bent = left + i + round(step * step * 0.012 * (1 if i % 3 else -1))
            share = step / reach
            sheet.put(row + step, bent + push(step / long), (4.6 if i % 3 == 0 else 3.4) - share * 2.4, 'leaf')


def creeper(sheet, x, row, long, seed=0, push=STILL):
    """A vine down over the edge, a leaf on one side or the other every few rows."""
    random = np.random.default_rng(seed + x)
    own = x
    for step in range(long):
        own += int(random.choice((-1, 0, 0, 0, 1)))
        at = own + push(step / long)
        sheet.put(row + step, at, 2.2, 'leaf')
        if step % 3 == 1:
            side = 1 if (step // 3 + seed) % 2 else -1
            sheet.put(row + step, at + side, 4.1, 'leaf')
            sheet.put(row + step + 1, at + side, 3, 'leaf')
            if random.random() < 0.4:
                sheet.put(row + step, at + side * 2, 3.3, 'leaf')


def root(sheet, x, row, long, seed=0, thick=2):
    random = np.random.default_rng(seed + 7)
    at, lean = float(x), random.uniform(-0.25, 0.25)
    for step in range(long):
        at += lean + random.choice((-0.6, 0, 0, 0.6))
        now = thick if step < long * 0.55 else 1
        for i in range(now):
            sheet.put(row + step, round(at) + i, (4 if i == 0 else 2) - step / long, 'root')


def wet(sheet, water=196, reach=13):
    """Dark and green toward the water, a last pale thread of dried slime over it."""
    rows = np.arange(sheet.tone.shape[0])[:, None]
    stone = np.isin(sheet.ink, BARE) & sheet.solid
    near = 1 - np.clip((water - rows) / reach, 0, 1)
    grain = sheet.patch * 0.5 + sheet.grit * 0.4
    green = stone & (near + grain > 0.72) & (rows <= water + 6)
    lit = sheet.tone.copy()
    sheet.ink[green] = INK['moss']
    sheet.tone[green] = np.clip(lit[green] * 0.62, 0, 3.4)
    dark = stone & ~green & (near > 0.6)
    sheet.tone[dark] -= 0.8


def mossed(sheet, box, share=0.55, ink='moss'):
    """Moss in the worn places of a stretch of masonry."""
    left, top, right, foot = box
    part = (slice(top, foot), slice(left, right))
    on = (sheet.patch[part] + sheet.grit[part] * 0.4 > share) & np.isin(sheet.ink[part], BARE) & ~np.isnan(sheet.tone[part])
    sheet.tone[part] = np.where(on, np.clip(sheet.tone[part] * 0.72, 0.6, 4), sheet.tone[part])
    sheet.ink[part] = np.where(on, INK[ink], sheet.ink[part])
