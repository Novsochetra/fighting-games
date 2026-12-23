"""The far temple's building stones: towers in their receding storeys and the stepped terraces they stand on. All is
drawn small and in few tones, square by square, lit from the upper left, as it lies in the haze across the moat."""
import numpy as np

from bm_kit_matter import noise

STONE, MOSS = 0, 1
CLEAR = np.nan


class Ruin:
    """How light each pixel is, in steps of its ramp, and whether it is stone or moss."""

    def __init__(self, width, height, seed=1):
        self.tone, self.ink = np.full((height, width), CLEAR), np.zeros((height, width), int)
        self.random = np.random.default_rng(seed)
        self.wear = noise((width, height), (7, 4), seed)

    def row(self, y, left, right, tones, ink=STONE):
        """A row from `left` up to `right`: one tone, or (tone in the light, in the middle, in the shade)."""
        if not 0 <= y < self.tone.shape[0]:
            return

        left, right = max(0, round(left)), min(self.tone.shape[1], round(right))
        if right <= left:
            return

        if np.ndim(tones):
            across = np.linspace(0, 1, right - left)
            tones = np.select([across < 0.34, across < 0.66], tones[:2], tones[2])

        self.tone[y, left:right], self.ink[y, left:right] = tones, ink

    def box(self, left, top, right, foot, tones, ink=STONE):
        for y in range(round(top), round(foot)):
            self.row(y, left, right, tones, ink)

    def cut(self, left, top, right, foot):
        self.tone[max(0, round(top)):round(foot), max(0, round(left)):round(right)] = CLEAR


def antefix(ruin, x, row, tall, lit):
    """A little stone flame on a cornice."""
    for up in range(tall):
        half = (tall - up) // 2
        ruin.row(row - 1 - up, x - half, x + half + 1, (lit, lit - 1, lit - 2.5))


def niche(ruin, x, foot, tall, wide=2):
    """A blind door: its frame lit on the left, its leaf dark, a pointed gable over it."""
    ruin.box(x - wide - 1, foot - tall, x + wide + 2, foot, 4)
    ruin.box(x + wide + 1, foot - tall, x + wide + 2, foot, 1.4)
    ruin.box(x - wide, foot - tall + 1, x + wide + 1, foot, 0.2)
    for up in range(wide + 2):
        ruin.row(foot - tall - 1 - up, x - wide - 1 + up, x + wide + 2 - up, (5, 4, 2))


def storey(ruin, x, foot, half, tall, door=True):
    """One storey of a tower: its wall between two corner piers, a blind door, a cornice wider than both."""
    ruin.box(x - half, foot - tall, x + half + 1, foot, (4, 3, 1))
    pier = max(1, half // 4)
    ruin.box(x - half + pier + 1, foot - tall, x - half + pier + 2, foot, 2)
    ruin.box(x + half - pier - 1, foot - tall, x + half - pier, foot, 0.4)
    if door and tall > 4:
        niche(ruin, x, foot, tall - 3, 1 if half < 9 else 2)

    top = foot - tall
    ruin.row(top, x - half, x + half + 1, (2, 1, 0.3))
    ruin.row(top - 1, x - half - 1, x + half + 2, (4.6, 3.4, 1.6))
    ruin.row(top - 2, x - half - 2, x + half + 3, (6, 5, 3))
    for side, lit in ((-half, 6), (half, 3.4)):
        antefix(ruin, x + side, top - 2, 3, lit)

    if half > 5:
        antefix(ruin, x, top - 2, 3, 5)

    return top - 2


def terrace(ruin, x, foot, half, steps, tall=5):
    """Steps of a pyramid, each with a moulded edge in the light."""
    for step in range(steps):
        reach = half - step * 5
        top = foot - tall
        ruin.box(x - reach, top, x + reach + 1, foot, (3.4, 2.6, 1.4))
        ruin.row(top, x - reach - 1, x + reach + 2, (6, 5, 3.6))
        ruin.row(top + 1, x - reach, x + reach + 1, (1.6, 1, 0.6))
        foot = top

    return foot


def stair(ruin, x, top, foot, half=4):
    """The steep steps up a pyramid's middle, between two cheeks."""
    for y in range(top, foot):
        ruin.row(y, x - half, x + half + 1, 5.4 if (y - top) % 2 == 0 else 1.8)
        ruin.row(y, x - half - 2, x - half, 5)
        ruin.row(y, x + half + 1, x + half + 3, 2)


def chapel(ruin, x, foot, half, tall, side):
    """The low half-vaulted wing on a tower's `side`, a window in it."""
    out = x + side * half
    left, right = min(x, out), max(x, out)
    ruin.box(left, foot - tall, right + 1, foot, 3.6 if side < 0 else 2)
    ruin.box(out - 2, foot - tall + 4, out + 3, foot - 3, 0.3)
    ruin.row(foot - tall, left - 1, right + 2, 5.4 if side < 0 else 3.4)
    ruin.row(foot - tall + 1, left, right + 1, 1)
    for up in range(6):
        ruin.row(foot - tall - 1 - up, left + (up * up // 4 if side < 0 else 0), right + 1 - (up * up // 4 if side > 0 else 0), 4.6 - up * 0.2 if side < 0 else 2.6)

    ruin.row(foot - 1, left - 1, right + 2, 5 if side < 0 else 3)


def tower(ruin, x, foot, half, body, storeys, crown=True):
    """A lotus-bud tower: its body with a porch and a door between two low wings, then storeys that draw in
    faster toward the top."""
    for side in (-1, 1):
        chapel(ruin, x + side * half, foot, max(6, half // 2), body - 7, side)

    ruin.box(x - half - 1, foot - 2, x + half + 2, foot, (5, 4, 2))
    row = storey(ruin, x, foot - 2, half, body - 2, door=False)
    porch(ruin, x, foot - 1, body - 3)
    for i, tall in enumerate(storeys):
        share = (i + 1) / (len(storeys) + 0.8)
        row = storey(ruin, x, row, max(3, round(half * (1 - share ** 2.3))), tall)

    if crown:
        for up, wide in enumerate((3, 4, 4, 3, 2, 1)):
            ruin.row(row - 1 - up, x - wide, x + wide + 1, (6, 4.4, 2) if up % 2 else (4.6, 3.4, 1.4))

    return row


def porch(ruin, x, foot, tall):
    """Two posts, a deep door between them and a gable of three curves over it."""
    for side, tone in ((-6, 5), (4, 3.6)):
        ruin.box(x + side, foot - tall, x + side + 2, foot, tone)
        ruin.box(x + side + 2, foot - tall, x + side + 3, foot, 1)

    ruin.box(x - 3, foot - tall + 1, x + 4, foot, 0)
    ruin.row(foot - tall, x - 7, x + 8, (6, 5, 3))
    for up, half in enumerate((6, 6, 4, 4, 2, 1)):
        ruin.row(foot - tall - 1 - up, x - half, x + half + 1, (5.4, 3.8, 1.8))

    ruin.row(foot - tall - 2, x - 3, x + 4, 1.4)
