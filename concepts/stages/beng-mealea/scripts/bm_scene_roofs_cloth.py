"""The big cloths of the raiders on the Gallery Roofs in the same wind that has their krama: the awning of
the camp, the patched tarp they hide behind, the red cloth over the watch. A fold runs through each from
the post it is tied to, its hem lifts as the fold goes by, and the loose end of its rope swings."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of
from bm_kit_matter import ramp
from bm_scene_roofs_tones import lightness

BEATS = 6
LINE = (20, 38, 58)
MADDER = ramp('#4a1a15', '#75251a', '#a0331f', '#c84a28', '#e27338', '#f6ad60')


def ladder(pixels, mask):
    """The cloth's own colours from dark to light, without its outline and its patches."""
    colours, count = np.unique(pixels[mask][:, :3], axis=0, return_counts=True)
    red, green, blue = colours.astype(int).T
    patch = (blue > red) | ((green * 2 < red + blue) & (red < 190) & (count < 90))
    colours = colours[(count > 5) & ~patch]

    return colours[np.argsort(lightness(colours.astype(float)[None])[0])]


def rippled(pixels, mask, held, reach=2.0, wave=22.0, folds=0.55, under=None, beats=BEATS):
    """The cloth of a picture (`mask`) on each beat of the wind. `held`: how much each pixel gives, 0
    where it is tied. Its hem keeps its outline; where it has lifted `under` shows, or what is behind."""
    tall, wide = mask.shape
    y, x = np.mgrid[0:tall, 0:wide]
    tones = ladder(pixels, mask)
    step = np.abs(pixels[..., None, :3].astype(int) - tones[None, None].astype(int)).sum(-1)
    near, step = step.min(-1) < 12, step.argmin(-1)
    dark = np.abs(pixels[..., :3].astype(int) - LINE).sum(-1) < 40

    found = []
    for beat in range(beats):
        turn = 2 * np.pi * (x / wave + y / (wave * 2.4) - beat / beats)
        lift = np.round(held * reach * (0.5 + 0.5 * np.sin(turn))).astype(int)
        from_row = np.clip(y + lift, 0, tall - 1)
        there = mask[from_row, x]

        fold = np.round(held * folds * 1.6 * np.cos(turn + 0.6)).astype(int)
        shaded = tones[np.clip(step + fold, 0, len(tones) - 1)]
        lit = np.where((near & ~dark)[..., None], shaded, pixels[..., :3])

        out = pixels.copy()
        out[mask] = 0 if under is None else (*under, 255)
        out[there, :3] = lit[from_row, x][there]
        out[there, 3] = 255
        hem = there & mask & (held > 0.12) & ~np.pad(there | ~mask & (pixels[..., 3] > 0), ((0, 1), (0, 0)))[1:]
        out[hem, :3] = LINE
        found.append(out)

    return found


def swung(frames, box, lean=(0, 1, 2, 1, 0, -1)):
    """A loose rope end: each row of it a little further over than the one above."""
    left, top, right, bottom = box
    for beat, out in enumerate(frames):
        part = out[top:bottom, left:right].copy()
        out[top:bottom, left:right] = 0
        for row in range(bottom - top):
            aside = round(lean[beat] * row / (bottom - top))
            for column in np.flatnonzero(part[row, :, 3]):
                at = left + column + aside
                if 0 <= at < out.shape[1]:
                    out[top + row, at] = part[row, column]

    return frames


def awning(whole):
    """The camp's: tied at the head of a tall pole and of a short one, its hem free between them."""
    pixels = np.asarray(whole).copy()
    y, x = np.mgrid[0:whole.height, 0:whole.width]
    mask = (pixels[..., 3] > 0) & (x >= 5) & (x < 53) & (y < 33) & (y >= 4)
    line = 5 + (x - 5) * 0.38
    held = np.clip((y - line) / 15, 0, 1) * np.clip((53 - x) / 14, 0, 1) * np.clip((x - 4) / 7, 0, 1)
    frames = swung(rippled(pixels, mask, held, 2.6, 26), (60, 26, whole.width, 36))

    return [Image.fromarray(each) for each in frames]


def tarp():
    """The lean-to a raider crouches behind: its sheet hangs from a sloping pole, laced at both sides and
    loose along its foot."""
    pixels = np.asarray(Image.open(home_of(BACKDROPS / 'dress/hide-tarp.png')).convert('RGBA')).copy()
    tall, wide = pixels.shape[:2]
    y, x = np.mgrid[0:tall, 0:wide]
    mask = (pixels[..., 3] == 255) & (x >= 4) & (x < 41) & (y > 9 + (x - 4) * 0.12) & (y < 36)
    held = np.clip((y - 10) / 16, 0, 1) * np.clip(np.minimum(x - 3, 41 - x) / 6, 0, 1)

    return [Image.fromarray(each) for each in rippled(pixels, mask, held, 1.5, 19, 0.9, (58, 34, 30))]


def watch_cloth(head):
    """The one over the watch deck, madder red against the evening, and the deck without it."""
    pixels = np.asarray(head).copy()
    y, x = np.mgrid[0:head.height, 0:head.width]
    mask = (pixels[..., 3] > 0) & (x >= 7) & (x < 40) & (y < 21) & (y > 2)
    dyed = pixels.copy()
    light = lightness(pixels)
    dark = light < 52
    dyed[mask, :3] = MADDER[np.clip((light - 60) / 33, 0, 5).round().astype(int)][mask]
    dyed[mask & dark, :3] = LINE
    dyed[~mask] = 0
    held = np.clip((y - 6) / 9, 0, 1) * np.clip(np.minimum(x - 6, 41 - x) / 8, 0, 1)
    bare = pixels.copy()
    bare[mask] = 0

    return [Image.fromarray(each[:26]) for each in rippled(dyed, mask, held, 2.2, 20, 0.6)], Image.fromarray(bare)
