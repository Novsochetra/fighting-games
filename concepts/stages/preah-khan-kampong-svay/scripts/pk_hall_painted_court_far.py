"""The end of the far wood and its row of pillars, which only the court of the last door shows. The layer is one painting that comes
round again, so there its first tree and its even pillars stood a second time: two of these are broken off, with what stood of
them in the water, and the wood goes on where the tree was. Every column is moved from beside it."""

# (first column, first row, past the last) as painted, the first column here, and whether it is turned over
MOVED = (
    # the head and the shaft of a pillar, and of its strokes on the water those of its upper part
    ((466, 97, 472, 104), 474, False), ((466, 120, 472, 128), 474, False),
    ((511, 97, 517, 107), 504, False), ((511, 117, 517, 128), 504, False),
    # the tree and its trunk
    ((474, 76, 495, 90), 539, True), ((543, 90, 547, 95), 548, False),
)


def uneven(layer):
    out = layer.copy()
    for (x0, y0, x1, y1), first, turned in MOVED:
        part = layer[y0:y1, x0:x1]
        out[y0:y1, first:first + x1 - x0] = part[:, ::-1] if turned else part

    return out
