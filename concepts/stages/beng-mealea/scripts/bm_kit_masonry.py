"""Matter a mason or a carpenter laid: bricks, cut blocks and boards. Each gives a field like
`cells` does, its joints on every piece's last column and last row."""
import numpy as np


def cut_up(length, sizes, random, apart=None, least=3):
    """Random lengths that fill `length` exactly, their joints clear of the ones in `apart`."""
    for _ in range(400):
        out, left = [], length
        while left > 0:
            size = int(random.integers(sizes[0], sizes[1] + 1))
            size = left if left - size < sizes[0] else size
            out.append(size)
            left -= size

        joints = np.cumsum(out)[:-1] if len(out) > 1 else np.array([length])
        if out[-1] <= sizes[1] + 2 and (apart is None or np.abs(joints[:, None] - apart[None]).min() >= least):
            return out

    return out


def pieces_field(size, boxes, random, worn=0.4):
    """The field of laid pieces: `boxes` are (left, top, wide, tall), running on past the edges."""
    width, height = size
    stone, gap = np.zeros((height, width), int), np.zeros((height, width))
    place = np.zeros((height, width, 2))
    for i, (left, top, wide, tall) in enumerate(boxes):
        y, x = np.mgrid[0:tall, 0:wide]
        into = (y + top) % height, (x + left) % width
        inner = np.minimum(np.minimum(x + 1, wide - 1 - x), np.minimum(y + 1, tall - 1 - y)).astype(float)
        for row, column in ((0, 0), (0, wide - 2), (tall - 2, 0), (tall - 2, wide - 2)):
            if random.random() < worn:
                inner[max(row, 0), max(column, 0)] = 0

        stone[into], gap[into] = i, inner
        place[into] = np.dstack([(x + 0.5) / wide * 2 - 1, (y + 0.5) / tall * 2 - 1])

    return dict(stone=stone, gap=gap, place=place, count=len(boxes), random=random)


def courses(size, talls, wides, seed, start=0, worn=0.4):
    """Level courses, `talls` over and over from row `start`, each broken where the last is not."""
    width, height = size
    random = np.random.default_rng(seed)
    boxes, top, last, i = [], start, None, 0
    while top < start + height:
        tall = talls[i % len(talls)]
        shift = int(random.integers(0, width))
        made = cut_up(width, wides, random)
        for _ in range(60):
            joints = (np.cumsum(made) + shift) % width
            if last is None or np.abs((joints[:, None] - last[None] + width / 2) % width - width / 2).min() >= 3:
                break

            shift = int(random.integers(0, width))
            made = cut_up(width, wides, random)

        left = shift
        for wide in made:
            boxes.append((left, top, wide, tall))
            left += wide

        last, top, i = joints, top + tall, i + 1

    return pieces_field(size, boxes, random, worn)


def boards(size, wides, longs, seed):
    """Upright boards side by side, each a run of lengths that end where its neighbours' do not."""
    width, height = size
    random = np.random.default_rng(seed)
    boxes, left = [], 0
    for wide in cut_up(width, wides, random):
        top = int(random.integers(0, height))
        for tall in cut_up(height, longs, random):
            boxes.append((left, top, wide, tall))
            top += tall

        left += wide

    return pieces_field(size, boxes, random, 0.2)
