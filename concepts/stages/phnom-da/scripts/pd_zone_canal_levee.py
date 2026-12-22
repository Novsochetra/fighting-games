"""What the fields' people left on the old canal's levee: a cart's wheel sunk in the mud against a boundary
post, flat from the side. Light from the left; the last three rows go under the turf."""
import numpy as np

from pd_back_water_fields import tones
from pd_back_water_kit import picture_of
from pd_zone_canal_gate_growth import tuft
from pd_zone_canal_limbs import limb, snapped
from pd_zone_canal_things import drawn

WOOD = tones('17130f', '2f2620', '4a3b2e', '6b5741', '94805f')
WIDTH, HEIGHT = 46, 38
HUB, RIM = (27, 24), 14
SPOKES = 11
# the felloe that has come away: its two ends, in radians from the right, clockwise
GONE = (-1.15, -0.5)


def cart_wheel():
    pixels = drawn(WIDTH, HEIGHT)
    limb(pixels, [(9, HEIGHT), (7, 4)], (5, 5), 14)
    snapped(pixels, (7, 4), (1, -3), 5)
    pale = pixels[..., :3].astype(int).sum(-1) > 420
    pixels[pale, :3] = (pixels[pale, :3] * 0.7).astype(np.uint8)
    pixels[9:12, 5:10, :3] = WOOD[1]
    pixels[10, 5:10, :3] = WOOD[3]

    rows, columns = np.mgrid[0:HEIGHT, 0:WIDTH]
    across, down = columns - HUB[0], rows - HUB[1]
    away, turn = np.hypot(across, down), np.arctan2(down, across)
    spokes(pixels, away, turn)
    felloes(pixels, away, turn)
    hub(pixels, away)

    chance = np.random.default_rng(6)
    for x, tall in ((5, 5), (13, 7), (18, 4), (22, 8), (27, 4), (31, 5), (35, 4), (39, 9), (43, 5)):
        tuft(pixels, x, HEIGHT - 1, chance, tall)

    return picture_of(pixels)


def spokes(pixels, away, turn):
    for which in range(SPOKES):
        if which == 7:
            continue

        angle = 0.2 + which * 2 * np.pi / SPOKES
        off = np.abs(np.angle(np.exp(1j * (turn - angle)))) * away
        on = (off < 0.95) & (away > 3) & (away < RIM - 1)
        pixels[on] = (*WOOD[3 if np.cos(angle) < 0.2 else 2], 255)


def felloes(pixels, away, turn):
    ring = (away > RIM - 3.4) & (away < RIM + 0.4)
    ring &= ~((turn > GONE[0]) & (turn < GONE[1]))
    light = -np.cos(turn) * 0.5 - np.sin(turn) * 0.8
    tone = np.clip(np.round(2 + light * 1.5 + (away > RIM - 1) * 0.6 - (away < RIM - 2.4) * 1.2), 0, 4).astype(int)
    pixels[ring] = np.dstack([np.array(WOOD)[tone], np.full(away.shape, 255)])[ring].astype(np.uint8)
    joints = ring & (np.abs(np.sin(turn * 3 + 0.4)) < 0.05)
    pixels[joints, :3] = WOOD[0]


def hub(pixels, away):
    for reach, tone in ((3.8, 1), (2.8, 3), (1.3, 0)):
        pixels[away < reach] = (*WOOD[tone], 255)
