"""Whole planes again. Cutting a painting to game size leaves lone pixels of almost the same tone all over a
stone or a board; a player sees them as noise. Each such speck takes the tone it differs least from.

    from np_planes import calmed
    save(calmed(settled(graded(wall))), 'dress/gl-bank.png')      # after `settled`, as the last step

A crack, a chip or a glint stands far enough from what is round it, and stays.
`firmed_up` does both, for a picture the haze has already drawn together: a small `near` keeps its hues apart.
"""
import numpy as np
from PIL import Image

from np_settle import eyes, settled

SMALL, NEAR = 2, 0.07
ROUND = [(-1, 0), (1, 0), (0, -1), (0, 1)]
CORNERS = [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def tones(pixels):
    """Every pixel's tone as a number, -1 where it is clear, and how each tone looks."""
    solid = pixels[..., 3] > 0
    numbers = np.full(solid.shape, -1)
    colours, index = np.unique(pixels[solid][:, :3], axis=0, return_inverse=True)
    numbers[solid] = index.reshape(-1)

    return numbers, colours


def beside(numbers, spot, ways):
    row, column = spot
    for down, across in ways:
        near = (row + down, column + across)
        if 0 <= near[0] < numbers.shape[0] and 0 <= near[1] < numbers.shape[1]:
            yield near


def patch(numbers, start, limit):
    """The pixels of one tone that hang together at `start`, given up once there are more than `limit`."""
    tone, found, stack = numbers[start], {start}, [start]
    while stack and len(found) <= limit:
        for near in beside(numbers, stack.pop(), ROUND + CORNERS):
            if near not in found and numbers[near] == tone:
                found.add(near)
                stack.append(near)

    return found


def closest(numbers, looks, spots):
    """The tone round a speck that it differs least from, and by how much."""
    tone = numbers[next(iter(spots))]
    around = {numbers[near] for spot in spots for near in beside(numbers, spot, ROUND)} - {-1, tone}
    if not around:
        return tone, np.inf

    gaps = {other: np.linalg.norm(looks[other] - looks[tone]) for other in around}
    best = min(gaps, key=gaps.get)

    return best, gaps[best]


def calmed(picture, small=SMALL, near=NEAR, rounds=2):
    pixels = np.asarray(picture.convert('RGBA')).copy()
    numbers, colours = tones(pixels)
    looks = eyes(colours)
    for _ in range(rounds):
        for start in zip(*np.nonzero(numbers >= 0)):
            spots = patch(numbers, start, small)
            if len(spots) > small:
                continue

            tone, gap = closest(numbers, looks, spots)
            if gap < near:
                for spot in spots:
                    numbers[spot] = tone

    solid = numbers >= 0
    pixels[solid, :3] = colours[numbers[solid]]

    return Image.fromarray(pixels)


def firmed_up(picture, near=0.02, small=SMALL):
    return calmed(settled(picture, near), small, near * 2.5)
