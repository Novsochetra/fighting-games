"""The sugar palms of the play plane, each crown on a trunk of its own (pd_zone_fields_crown.py).
One stands straight, one was washed out from under and leans over the breach."""
import numpy as np
from PIL import Image

from pd_dress_water_finish import few
from pd_dress_water_motion import shadowed
from pd_zone_fields_crown import HEART, SIZE, crown
from pd_zone_fields_tools import bezier, bodied, ringed
from pd_zone_fields_warm import skylit

BARK = [(176, 172, 150), (150, 142, 122), (118, 110, 96), (88, 82, 74), (62, 60, 58), (44, 44, 46)]


def rings(step, across):
    """The scars of fallen fronds: a dark line every five pixels up the trunk, bowed with its round."""
    return 1.6 * ((step + across ** 2 * 1.5) % 5 < 1.1) + 0.5 * np.sin(step * 0.9)


def trunk(size, spots, widths):
    return bodied(size, bezier(*spots), widths, BARK, rings)


def straight(sway=0, tall=134):
    """A palm as tall as a house: a trunk that swells at the foot, with its crown's dry skirt."""
    size = (SIZE[0] + 8, tall)
    middle = size[0] // 2
    pixels = trunk(size, ((middle - 2, tall), (middle - 4, tall * 0.62), (middle, HEART[1] + 4)), (8, 6))
    foot = bodied(size, bezier((middle - 3, tall), (middle - 2, tall - 5), (middle - 2, tall - 12)), (13, 8), BARK, rings)
    pixels = np.where(foot[..., 3:] > 0, foot, pixels)
    out = Image.fromarray(ringed(pixels))
    canvas = Image.new('RGBA', (out.width, tall))
    canvas.alpha_composite(out.crop((0, out.height - tall, out.width, out.height)))
    canvas.alpha_composite(crown(sway), (middle - HEART[0] + 1, 0))

    return shadowed(canvas)


def one_palette(frames, most=28):
    """The frames side by side cut down to one set of colours, so nothing flickers but the fronds;
    each padded on the right to the widest, as all stand on their lower left corner."""
    width, height = max(frame.width for frame in frames), max(frame.height for frame in frames)
    row = Image.new('RGBA', (width * len(frames), height))
    for i, frame in enumerate(frames):
        row.alpha_composite(frame, (i * width, height - frame.height))
    row = few(row, most)

    return [row.crop((i * width, 0, (i + 1) * width, height)) for i in range(len(frames))]


def palm_pieces():
    from pd_zone_fields_palm_lean import in_the_day

    straights = one_palette([skylit(straight(sway), 0.42) for sway in (0, 1, 2)])
    leans = one_palette([in_the_day(sway) for sway in (0, 1, 2)])
    out = {f'fields-palm-{i}': frame for i, frame in enumerate(straights)}

    return {**out, **{f'fields-palm-lean-{i}': frame for i, frame in enumerate(leans)}}
