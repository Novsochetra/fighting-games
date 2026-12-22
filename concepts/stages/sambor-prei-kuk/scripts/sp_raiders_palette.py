"""A whole sheet, or a strip, folded into one small palette, and saved as the game's sheets are:
indexed, its clear colour first, no pixel half clear."""
import numpy as np
from PIL import Image


def to_lab(rgb):
    c = np.asarray(rgb, float) / 255
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    xyz = c @ np.array([[0.4124, 0.2126, 0.0193], [0.3576, 0.7152, 0.1192], [0.1805, 0.0722, 0.9505]])
    xyz = xyz / (0.9505, 1, 1.089)
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)

    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], axis=-1)


# the krama's red and its checks are few pixels, but they are what tells a raider of this mission
KRAMA = np.array([(216, 44, 36), (150, 26, 30), (240, 190, 168)], float)


def pick_palette(colours, counts, size, kept):
    """k-means over the sheet's colours, begun from the ones furthest apart; the `kept` colours have a
    place of their own"""
    lab, weight = to_lab(colours), np.sqrt(counts)
    chosen = [int(counts.argmax())]
    gap = np.linalg.norm(lab - lab[chosen[0]], axis=1)
    while len(chosen) < size - len(kept):
        chosen.append(int((gap * weight ** 0.5).argmax()))
        gap = np.minimum(gap, np.linalg.norm(lab - lab[chosen[-1]], axis=1))

    colours, counts = np.vstack([colours, kept]), np.append(counts, np.full(len(kept), 1e7))
    centres, lab, weight = np.vstack([lab[chosen], to_lab(kept)]), to_lab(colours), np.sqrt(counts)
    for _ in range(40):
        nearest = np.linalg.norm(lab[:, None] - centres[None], axis=2).argmin(axis=1)
        for i in range(size):
            mine = nearest == i
            if mine.any():
                centres[i] = np.average(lab[mine], axis=0, weights=weight[mine])

    nearest = np.linalg.norm(lab[:, None] - centres[None], axis=2).argmin(axis=1)
    palette = [np.average(colours[nearest == i], axis=0, weights=counts[nearest == i]) if (nearest == i).any()
               else (0, 0, 0) for i in range(size)]

    return np.round(palette).astype(int)


def save_indexed(image, path, colours=31, kept=KRAMA):
    """`image` is a float RGBA array"""
    solid = image[..., 3] > 127
    pixels = image[solid][:, :3].round().clip(0, 255).astype(int)
    unique, counts = np.unique(pixels // 4 * 4 + 2, axis=0, return_counts=True)
    palette = pick_palette(unique.astype(float), counts, min(colours, len(unique) + len(kept)), kept)
    lab, paint = to_lab(palette), to_lab(pixels)
    nearest = np.concatenate([np.linalg.norm(part[:, None] - lab[None], axis=2).argmin(axis=1)
                              for part in np.array_split(paint, max(1, len(paint) // 20000))])

    index = np.zeros(solid.shape, np.uint8)
    index[solid] = nearest + 1
    out = Image.fromarray(index, 'P')
    out.putpalette([0, 0, 0, *palette.reshape(-1).tolist()])
    out.save(path, transparency=0, optimize=True)


def sheet_of(strips):
    """a row per strip, a cell per frame"""
    height, width = next(iter(strips.values()))[0].shape[:2]
    out = np.zeros((height * len(strips), width * max(len(frames) for frames in strips.values()), 4))
    for row, frames in enumerate(strips.values()):
        for column, frame in enumerate(frames):
            out[row * height:(row + 1) * height, column * width:(column + 1) * width] = frame

    return out
