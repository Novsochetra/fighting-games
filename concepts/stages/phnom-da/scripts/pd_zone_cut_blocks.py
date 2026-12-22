"""The quarry's sawn blocks as they lie about the Laterite Cut: one block's face, and those on the sledge."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_dress_hill_lift import finished, lift
from pd_hill_kit import picture_of, rgba
from pd_zone_cut_wood import ROPE

LATERITE = [(42, 16, 16), (69, 24, 17), (95, 33, 19), (122, 44, 22), (147, 57, 26), (173, 74, 32),
            (200, 98, 42), (217, 118, 44), (240, 140, 70)]
# the wet top edge: soaked stone, the storm's grey lying on it in runs
WET = [(178, 112, 82), (190, 128, 100), (164, 172, 170)]
MOSS = [(61, 67, 29), (90, 97, 42), (122, 128, 56), (154, 156, 74)]


def block_face(pixels, box, light, seed, ramp=LATERITE, wet=WET):
    """A sawn laterite block: pitted, lit from the fire on the left, its top wet."""
    left, top, wide, tall = box
    rng = np.random.default_rng(seed)
    for y in range(tall):
        for x in range(wide):
            tone = light + 1.6 * (x < 2) - 1.4 * (x > wide - 3) - 0.08 * y - 1.2 * (y > tall - 3)
            tone += rng.choice((0, 0, 0, -1, 1)) * 0.6 - 1.4 * (rng.random() < 0.08)
            pixels[top + y, left + x] = (*ramp[int(np.clip(round(tone), 0, 8))], 255)
    for x in range(left + 1, left + wide - 1):
        pixels[top, x] = (*wet[2 if (x + seed) // 4 % 3 == 0 else x // 3 % 2], 255)
    pixels[top + 1, left + 2:left + wide - 3] = (*ramp[6], 255)
    pixels[top + tall - 1, left:left + wide] = (*ramp[0], 255)


def mossy(pixels, left, top, wide, seed):
    rng = np.random.default_rng(seed)
    for x in range(left, left + wide):
        long = int(rng.integers(1, 4)) if rng.random() < 0.7 else 0
        for down in range(long):
            pixels[top + down, x] = (*MOSS[3 - min(down, 3) - (x % 3 == 0)], 255)


def flat_ends():
    """`cut-blocks`: the sledge's blocks, their right ends the same front face as the rest of them, with
    one line of shade, where they were painted as a side seen from the corner."""
    pixels = rgba(Image.open(home('dress/hide-blocks.png')))
    for rows, first, last in ((slice(1, 15), 47, 53), (slice(16, 30), 56, 62)):
        for i, column in enumerate(range(first, last)):
            face = pixels[rows, first - 2 - i % 7].copy()
            pixels[rows, column, :3] = face[:, :3]
        pixels[rows, last - 1, :3] = LATERITE[1]

    return picture_of(topped(on_runners(soaked(pixels))))


# the block on the top course: how wide it is, its left end on the stack, and the rows it adds
TOPMOST, TOP_LEFT, ADDED = 26, 14, 20


def topped(pixels):
    """One more block on the two courses, still in the ropes it was let down in: it makes the stack the first
    thing seen on its screen."""
    block = rgba(finished(lift('tile-foot-dress-r2', 0, TOPMOST), 'cut'))
    light = block[..., :3].max(-1)
    roped = (block[..., 1] > block[..., 0] * 0.52) & (light > 90)
    steps = np.clip(light // 30 + (light > 40) * 0.6 + (np.arange(block.shape[0]) < 4)[:, None], 0, 5).round().astype(int)
    twine = np.array(ROPE)[np.clip(light // 62, 0, 3).astype(int)]
    block[..., :3] = np.where(roped[..., None], twine, np.array(LATERITE)[steps])
    out = np.zeros((pixels.shape[0] + ADDED, pixels.shape[1], 4))
    out[ADDED:] = pixels
    top = ADDED + int(np.flatnonzero(pixels[:, TOP_LEFT + TOPMOST // 2, 3] > 0)[0]) + 1 - block.shape[0]
    place = out[top:top + block.shape[0], TOP_LEFT:TOP_LEFT + block.shape[1]]
    place[block[..., 3] > 200] = block[block[..., 3] > 200]
    for x in range(TOP_LEFT + 2, TOP_LEFT + block.shape[1] - 2):
        out[top + 1, x, :3] = WET[(0, 1, 2, 0, 1, 1)[x // 2 % 6]]

    return out


# the sledge's last rows: under its planks, the runners it lies on and the bench they press into
UNDER_PLANKS, RUNNER, BED = 34, 36, 38
TIMBER = [(24, 14, 12), (52, 36, 24), (84, 60, 38), (112, 84, 54)]


def on_runners(pixels):
    """Two dark runners under the sledge's planks, set down in the wet gravel, for the pale stones it was
    painted on: those read as daylight under the stack."""
    solid = np.flatnonzero(pixels[UNDER_PLANKS, :, 3] > 0)
    first, last = solid[0], solid[-1]
    pixels[UNDER_PLANKS:] = 0
    pixels[UNDER_PLANKS:RUNNER, first:last + 1] = (*TIMBER[0], 255)
    for x in range(first + 1, last):
        grain = (x * 7) % 13 < 9
        pixels[RUNNER, x] = (*TIMBER[3 if grain else 2], 255)
        pixels[RUNNER + 1, x] = (*TIMBER[2 if grain else 1], 255)
    pixels[BED, first + 2:last - 1] = (*TIMBER[0], 255)
    pixels[BED + 1, first + 3:last - 2] = (*TIMBER[0], 130)

    return pixels


def soaked(pixels):
    """The painted blocks as dark as the storm leaves the benches, its grey in short runs on what of them
    lies open to the sky."""
    red = (pixels[..., 0] > pixels[..., 2] * 1.7) & (pixels[..., 3] > 0)
    pixels[red, :3] *= (0.86, 0.84, 0.88)
    rng = np.random.default_rng(16)
    for x in range(pixels.shape[1] - 4):
        top = int(np.argmax(pixels[:, x, 3] > 0)) + 1
        if red[top, x] and rng.random() < 0.09:
            pixels[top, x:x + int(rng.integers(2, 5)), :3] = WET[2]

    return pixels
