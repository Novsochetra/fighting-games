"""The doves a fall frightens out of the tower, cut from the paintings."""
from sp_painted import animal, packed

# where each starts from, and how it goes
DOVES = [((0, 0), (2.9, -2.1)), ((-9, 3), (3.4, -1.5)), ((6, 5), (2.2, -2.6)), ((-16, 1), (-2.6, -2.2)), ((12, 2), (3.8, -2.0))]
# the painting's own beats: wings up, half way, down
BEATS = [(1, None), (3, None), (4, (24, 0, 48, 23))]


def dove_wings(i, bird):
    """a dove's picture on this frame: it is seen smaller as it flies off, each on its own beat"""
    near = i + bird % 3
    wide = 12 if near < 6 else 8 if near < 11 else 5
    number, box = BEATS[[0, 1, 2, 1][(i + bird) % 4]]

    return animal('bs-life-birds', number, box=box, width=wide, flip=DOVES[bird][1][0] < 0, sat=0.7, light=1.05)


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
