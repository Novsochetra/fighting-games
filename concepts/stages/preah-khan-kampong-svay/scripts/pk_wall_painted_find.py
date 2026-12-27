"""Finds which stones fill a length of wall: band by band, as a mason does, with whole stones whose sizes fit and an even
joint between them. It only prints numbers, which `pk_wall_painted_courses.py` keeps; nothing is painted here. The tunnel's
far wall was found with it, the walls in the light were laid by hand.

    ~/flux3-env/bin/python pk_wall_painted_find.py
"""
import random
from collections import Counter
from functools import cache

from pk_wall_painted_settle import coursed
from pk_wall_painted_stones import outline, stones
from pk_wall_painted_tones import kinds

# what is asked for: a number to try again with, and bands of (top row, height, first column, past the last)
WANTED = {
    'far': (2, [(171, 25, 140, 436), (146, 24, 140, 436), (124, 21, 140, 436)]),
}
# the joint between them, and the widest stone: those of a wall in the dusk are small, with thin joints
GAP, WIDEST = 1, 41
SLACK, TRIES, LONG, TASTE = 2, 9000, 28, 0.8


@cache
def sizes():
    found = {number: outline(number)[1].shape[::-1] for number in range(1, stones().max() + 1)}

    return {number: size for number, size in found.items() if size[0] <= WIDEST}


def heaps(height):
    """What fills a band from its top to its foot: one stone, one on another, or two small ones on or under a long one."""
    size = sizes()
    found = [((number,),) for number, (_wide, high) in size.items() if 0 <= height - high <= SLACK]
    flat = [number for number, (_wide, high) in size.items() if high < height - 7]
    for upper in flat:
        for lower in flat:
            left = height - size[upper][1] - size[lower][1] - GAP
            if upper == lower or not 0 <= left <= SLACK:
                continue

            aside = size[upper][0] - size[lower][0]
            if abs(aside) <= 4:
                found.append(((upper,), (lower,)))
            for other in flat:
                if other in (upper, lower) or abs(size[other][0] + GAP - abs(aside)) > 3:
                    continue
                if aside < 0 and abs(size[other][1] - size[upper][1]) <= 2:
                    found.append(((upper, other), (lower,)))
                if aside > 0 and abs(size[other][1] - size[lower][1]) <= 2:
                    found.append(((upper,), (lower, other)))

    return found


def wide(row):
    return sum(sizes()[number][0] for number in row) + GAP * (len(row) - 1)


def cost(picked, width, used, joints, first):
    """How badly a band fits: its width, a stone that stands near already, two neighbours of one kind, a joint over a
    joint."""
    kind, at = kinds(), first
    names = [number for heap in picked for row in heap for number in row]
    total = 5 * abs(width) + sum(14 * used[number] for number in names)
    total += sum(60 for count in Counter(names).values() if count > 1)
    # a wall is neither all small stones nor a few long ones
    total += 1.5 * len(names) + sum(0.6 * max(sizes()[number][0] - LONG, 0) for number in names)
    for heap, after in zip(picked, [*picked[1:], None]):
        if after and kind[heap[0][-1]] == kind[after[0][0]]:
            total += 5
        if after and kind[heap[-1][-1]] == kind[after[-1][0]]:
            total += 5
        if len(heap) > 1 and kind[heap[0][0]] == kind[heap[1][0]]:
            total += 4
        at += max(map(wide, heap)) + GAP
        total += 7 * any(abs(at - joint) < 4 for joint in joints)

    return total


def band(chance, choices, first, past, used, joints):
    best = (1e9, None)
    for _ in range(TRIES):
        picked, left = [], past - first
        while left > 9:
            fits = [heap for heap in chance.sample(choices, min(24, len(choices))) if max(map(wide, heap)) <= left + 2]
            if not fits:
                break
            picked.append(fits[0])
            left -= max(map(wide, fits[0])) + GAP
        if picked:
            best = min(best, (cost(picked, left + GAP, used, joints, first), picked), key=lambda one: one[0])

    return best


def laid_out(name, seed, bands):
    """`bands`: (top row, height, first column, past the last), the lowest first."""
    chance, joints = random.Random(seed), []
    # a taste of its own for every seed, or every narrow wall would be of the same few stones
    used = {number: TASTE * chance.random() for number in sizes()}
    lines = []
    for top, height, first, past in bands:
        price, picked = band(chance, heaps(height), first, past, used, joints)
        at, joints = first, []
        for heap in picked:
            for number in (number for row in heap for number in row):
                used[number] += 1
            lines.append((at, top, height, heap))
            at += max(map(wide, heap)) + GAP
            joints.append(at)
        print(f'    # {name}: {top} to {top + height}, cost {price:.0f}, ends at {at - GAP} of {past}')
    print(f"    '{name}': {coursed(lines, GAP)},")


if __name__ == '__main__':
    for name, (seed, bands) in WANTED.items():
        laid_out(name, seed, bands)
