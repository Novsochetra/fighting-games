"""The doves a fall frightens out of the tower: the dove that sits about the mission (`by-hand/dove.png`)."""
from sp_painted import FLIP, by_hand, packed, smaller

# where each starts from, and how it goes
DOVES = [((0, 0), (2.9, -2.1)), ((-9, 3), (3.4, -1.5)), ((6, 5), (2.2, -2.6)), ((-16, 1), (-2.6, -2.2)), ((12, 2), (3.8, -2.0))]
# (until which frame, how many times smaller): it starts as big as the dove that sat on the tower
SIZES = [(5, 1), (8, 1.6), (11, 2.4), (99, 4)]


def dove_wings(i, bird):
    """a dove's picture on this frame: it is seen smaller as it flies off, each on its own beat"""
    gone = i + bird % 3
    beat = [1, 2, 3, 2][(i + bird) % 4]
    by = next(by for until, by in SIZES if gone < until)
    dove = by_hand('dove', 4)[beat]
    if by > 1:
        dove = smaller(dove, by, 14, f'dove-{beat}')

    return dove.transpose(FLIP) if DOVES[bird][1][0] < 0 else dove


def dove_frames(count=14, frame=(170, 104), foot=(76, 96)):
    """a handful of doves bursting up and away until they are out of sight"""
    frames = []
    for i in range(count):
        placed = []
        for bird, ((x, y), (dx, dy)) in enumerate(DOVES):
            dove = dove_wings(i, bird)
            # each stroke down lifts it
            lift = 2 if (i + bird) % 4 == 3 else 0
            placed.append((dove, round(foot[0] + x + dx * i * 1.5) - dove.width // 2, round(foot[1] + y + dy * i * 1.5) - 1 - lift))

        frames.append(packed(frame, *placed))

    return frames
