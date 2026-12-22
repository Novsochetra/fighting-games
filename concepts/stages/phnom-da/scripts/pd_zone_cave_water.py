"""The Cave's clear water: the rain that comes down the hole he fell by in strands, and the drops that
fall from the squeeze's roof into their puddles; four frames each, drawn in code."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS
from pd_hill_kit import picture_of
from pd_kit_matter import noise, ramp

CLEAR = ramp('#6f8796', '#93abb8', '#b9ced6', '#dbe8ec', '#f3fafa')
RUN = 7


def strand_mask(size, strand, frame, seed):
    """One strand: (middle at the top, middle at the foot, width at the top, at the foot, how broken)."""
    width, height = size
    top_x, foot_x, top_w, foot_w, broken = strand
    y = np.arange(height)[:, None]
    x = np.arange(width)[None]
    share = y / (height - 1)
    middle = top_x + (foot_x - top_x) * share ** 1.4 + np.sin(y / 9 + top_x) * share * 1.4
    half = (top_w + (foot_w - top_w) * share ** 0.8) / 2
    across = (x + 0.5 - middle) / half
    # the grain wraps every four frames' run, so the strands slide down for ever without a jump
    grain = noise((width, RUN * 4), (2, RUN / 2), seed)
    moving = grain[(np.arange(height)[:, None] - frame * RUN) % (RUN * 4), x]
    gaps = moving > 0.55 - broken * share

    return np.where((np.abs(across) <= 1) & ~gaps, 1 - np.abs(across), np.nan)


def pour(size, strands, frame, seed):
    """Strands side by side, see-through at their edges and between their breaks, brightest down the
    middle of each, a little spray where they spread at the foot."""
    width, height = size
    tone = np.full((height, width), np.nan)
    for i, strand in enumerate(strands):
        mask = strand_mask(size, strand, frame, seed + i * 7)
        tone = np.where(np.isnan(tone), mask, np.fmax(tone, mask))
    random = np.random.default_rng(seed * 10 + frame)
    for _ in range(width // 2):
        x, y = random.integers(0, width), random.integers(int(height * 0.78), height - 4)
        tone[y, x] = random.uniform(0.3, 0.7)
    foam = noise((width, 16), (3, 4), seed + frame)[:4] + 0.7 - np.abs(np.arange(width) - width / 2) / (width / 2)
    tone[-4:] = np.where(foam > 0, np.clip(foam, 0, 1), tone[-4:])
    shown = ~np.isnan(tone)
    level = np.clip(np.nan_to_num(tone) * 4.4, 0, 4).astype(int)
    pixels = np.zeros((height, width, 4))
    pixels[..., :3] = CLEAR[level]
    # it gathers off the rock over its first rows
    gather = np.clip(np.arange(height) / 6, 0.35, 1)[:, None]
    pixels[..., 3] = np.where(shown, (70 + np.nan_to_num(tone) * 150) * gather, 0)

    return picture_of(pixels)


def drop(frame, fall=44):
    """A drop gathers under the rock, lets go, and rings its puddle: 11 wide, `fall` + 5 tall."""
    pixels = np.zeros((fall + 5, 11, 4))
    if frame == 0:
        pixels[0:2, 5] = (*CLEAR[3], 200)
    elif frame in (1, 2, 3):
        y = int(fall * (frame / 3) ** 2)
        pixels[y:y + 3, 5] = (*CLEAR[4], 230)
        pixels[max(y - 2, 0):y, 5] = (*CLEAR[2], 90)
    else:
        spread = frame - 3
        row = fall + 2
        for side in (-1, 1):
            pixels[row, 5 + side * (1 + spread * 2)] = (*CLEAR[4], 220 - spread * 60)
            pixels[row - 1 - spread, 5 + side * spread] = (*CLEAR[3], 160 - spread * 40)
        pixels[row + 1, 5 - spread * 2:6 + spread * 2] = (*CLEAR[1], 90)

    return picture_of(pixels)


def rainwater(name, wide=None):
    """The storm's own water, clear and cold beside the flood's silt: a run-off's strands regraded, its
    middle `wide` columns only, the outer ones thinned till the rock behind shows through."""
    pixels = np.asarray(Image.open(BACKDROPS / f'fx/{name}.png').convert('RGBA')).astype(float)
    if wide:
        first = (pixels.shape[1] - wide) // 2
        pixels = pixels[:, first:first + wide].copy()
        far = np.abs(np.arange(wide) + 0.5 - wide / 2) / (wide / 2)
        pixels[..., 3] *= np.clip(1.25 - far * 0.85, 0, 1)[None]
    light = (pixels[..., :3] @ np.array([0.3, 0.59, 0.11]) / 255)[..., None]
    pixels[..., :3] = np.array([92, 108, 122]) + (np.array([236, 246, 244]) - np.array([92, 108, 122])) * np.clip(
        (light - 0.4) / 0.55, 0, 1)

    return picture_of(pixels)
