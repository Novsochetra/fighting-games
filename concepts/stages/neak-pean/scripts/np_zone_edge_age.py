"""A thousand years on the laterite of Baray's Edge: each stone its own step from iron-red toward grey-brown, warm
only in the rows the low sun meets, brown-green where the lake has stood. Whole stones take one tone, so
the painter's pits and chips stay as they were."""
import numpy as np

LIGHT = np.array([0.3, 0.59, 0.11])
# five steps of age: (colour kept, light by red, green, blue)
AGES = [(0.45, (1.10, 1.15, 1.00)), (0.36, (1.06, 1.13, 1.00)), (0.42, (0.99, 1.04, 0.91)), (0.31, (1.14, 1.19, 1.04)),
        (0.49, (1.04, 1.07, 0.90))]
SUN = (0.62, (1.12, 1.12, 0.94))
WET = (0.5, (0.50, 0.58, 0.46))
# rows under the turf the sun still meets, and the row from which a stone's middle counts as wet
SUNLIT, TIDE = 10, 184
# a face's light rim is held down to this much of what it stands over the stone
RIM, OVER = 132, 0.45


def red_stone(pixels):
    """Laterite, its joints and pits, told from bark, turf and sandstone by its hue."""
    red, green, blue = (pixels[..., i].astype(float) for i in range(3))

    return (pixels[..., 3] > 0) & (green < red * 0.66) & (blue < red * 0.72)


def stones_of(pixels, joined):
    """Every stone's number; joints and pits go with whichever stone lies next to them."""
    light = pixels[..., :3] @ LIGHT
    labels = joined(red_stone(pixels) & (light > 44))
    for _ in range(3):
        bare = labels == 0
        for shift, axis in ((1, 0), (-1, 0), (1, 1), (-1, 1)):
            near = np.roll(labels, shift, axis)
            labels = np.where(bare & (labels == 0), near, labels)

    return labels


def toned(rgb, kept, by):
    grey = (rgb @ LIGHT)[..., None]

    return (grey + (rgb - grey) * kept) * by


def shares(depth, low):
    """How far a stone stands in the sun and in the wet, by its place on the road."""
    sunny = np.clip(1.4 - depth / SUNLIT, 0, 1)
    wet = np.clip((low - TIDE + 8) / 12, 0, 1)

    return sunny[..., None], wet[..., None]


def aged(pixels, joined, depth, rows):
    """`depth` is how many rows a pixel lies under the ground's surface, `rows` its row on the screen."""
    labels = stones_of(pixels, joined)
    count = labels.max() + 1
    age = np.array(AGES, dtype=object)[(np.arange(count) * 7 + 3) % len(AGES)]
    kept = np.array([one[0] for one in age])[labels][..., None]
    by = np.array([one[1] for one in age])[labels]

    rgb = pixels[..., :3].astype(float)
    old = toned(rgb, kept, by)
    light = np.maximum((old @ LIGHT)[..., None], 1)
    old = old * np.where(light > RIM, (RIM + (light - RIM) * OVER) / light, 1)

    size = np.maximum(np.bincount(labels.ravel(), minlength=count), 1)
    middle = (np.bincount(labels.ravel(), rows.ravel(), count) / size)[labels]
    sunny, wet = shares(depth, middle)
    warm = old * (1 - sunny) + toned(rgb, *SUN) * sunny
    warm = warm * (1 - wet) + toned(rgb, *WET) * wet

    out = pixels.copy()
    mask = red_stone(pixels)
    out[mask, :3] = np.clip(warm, 0, 255).round()[mask]

    return out
