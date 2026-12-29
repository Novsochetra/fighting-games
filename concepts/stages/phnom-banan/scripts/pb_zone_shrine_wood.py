"""Timber, rope, chain and iron for the Shrine Cave and the cliff path before it, drawn pixel by pixel
in the browns of the raiders' planks: light on the upper left, a dark line on the lower right."""
import numpy as np

WOOD = {name: np.array([int(value[i:i + 2], 16) for i in (1, 3, 5)] + [255], np.uint8)
        for name, value in {
            'edge': '#33231c', 'deep': '#553823', 'mid': '#7d5630', 'warm': '#a27640', 'lit': '#d0a35c', 'shine': '#efd092',
            'rope': '#d9c08a', 'rope-deep': '#8c7448', 'iron': '#33454a', 'iron-lit': '#7f9a98', 'hole': '#22393c', 'shade': '#54767a',
        }.items()}


def dot(canvas, x, y, ink):
    if 0 <= y < canvas.shape[0] and 0 <= x < canvas.shape[1]:
        canvas[y, x] = WOOD[ink]


def timber(canvas, start, end, wide=5):
    """A straight pole between two spots; its long side facing up or left is the lit one."""
    (x0, y0), (x1, y1) = start, end
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    upright = abs(y1 - y0) >= abs(x1 - x0)
    inks = {3: ['lit', 'mid', 'edge'], 4: ['lit', 'warm', 'deep', 'edge'], 5: ['lit', 'warm', 'mid', 'deep', 'edge'],
            6: ['shine', 'lit', 'warm', 'mid', 'deep', 'edge']}[wide]
    for i in range(steps + 1):
        x, y = round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)
        for side, ink in enumerate(inks):
            grain = 'mid' if ink == 'warm' and (i * 7 + side) % 11 == 0 else ink
            dot(canvas, x + side if upright else x, y if upright else y + side, grain)


def binding(canvas, x, y, wide, rows=4):
    """Turns of rope round a pole."""
    for row in range(rows):
        for column in range(-1, wide + 1):
            dot(canvas, x + column, y + row, 'rope' if row % 2 == 0 and column < wide - 1 else 'rope-deep')


def beam_end(canvas, x, y, wide=9, tall=7):
    """The square end of a beam let into the rock, seen from the front, with its shadow on the rock."""
    canvas_shade(canvas, x + 2, y + 2, wide, tall)
    for row in range(tall):
        for column in range(wide):
            rim = row in (0, tall - 1) or column in (0, wide - 1)
            ink = 'edge' if rim else 'warm' if (row + column) % 4 else 'mid'
            dot(canvas, x + column, y + row, 'lit' if row == 1 and not rim else ink)


def canvas_shade(canvas, x, y, wide, tall, share=0.45):
    part = canvas[max(y, 0):y + tall, max(x, 0):x + wide]
    solid = part[..., 3] > 0
    part[solid, :3] = np.round(part[solid, :3] * (1 - share) + WOOD['shade'][:3] * share).astype(np.uint8)


def socket(canvas, x, y, wide=7):
    """The notch cut in the rock where a prop's foot stands: a dark mouth on a lit sill."""
    for column in range(-1, wide + 1):
        dot(canvas, x + column, y, 'hole')
        dot(canvas, x + column, y + 1, 'hole' if 0 <= column < wide - 1 else 'shade')
        dot(canvas, x + column, y + 2, 'shine')


def prop(canvas, x, top, foot, wide=5):
    """A post under the walk: beam end, post, lashing, its foot in a notch, its shadow to the right."""
    for row in range(top, foot):
        canvas_shade(canvas, x + wide, row, 3, 1)

    socket(canvas, x - 1, foot - 1, wide + 2)
    timber(canvas, (x, top), (x, foot - 1), wide)
    beam_end(canvas, x - 2, top - 4, wide + 4)
    binding(canvas, x, top + 5, wide)


def chain(canvas, start, end, sag):
    """Links between two spikes, hanging a little."""
    (x0, y0), (x1, y1) = start, end
    for i in range(x1 - x0 + 1):
        share = i / max(1, x1 - x0)
        y = round(y0 + (y1 - y0) * share + 4 * sag * share * (1 - share))
        dot(canvas, x0 + i, y, 'iron-lit' if i % 5 in (1, 2) else 'iron')
        dot(canvas, x0 + i, y + 1, 'iron' if i % 5 != 4 else 'iron-lit')
        canvas_shade(canvas, x0 + i, y + 2, 1, 1, 0.5)


def spike(canvas, x, y):
    for column, row, ink in [(0, 0, 'iron-lit'), (1, 0, 'iron'), (0, 1, 'iron'), (1, 1, 'iron'), (-1, 0, 'iron'), (0, 2, 'hole'), (1, 2, 'hole')]:
        dot(canvas, x + column, y + row, ink)
