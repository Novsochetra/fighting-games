"""The grade of a zone: the painter's hot reds and yellows calmed toward the plan's palette, his black lines
and grey recesses turned to deep dusty teal. Colours only; no pixel moves.
"""
import numpy as np

from pk_sheet import light, onto, palette_of, solid

DEEP = np.array([25.0, 33.0, 41.0])
DUSK = np.array([50.0, 72.0, 80.0])


def graded(values, saturation=0.84, brightness=0.94, dusk=0.5, shadow=95):
    """`shadow`: how light a tone may be and still turn toward teal; `dusk`: how far the darkest go."""
    out = values.copy()
    paint = out[solid(out)]
    tone = light(paint)[:, None]
    colour = tone + (paint[:, :3] - tone) * saturation
    share = np.clip((shadow - tone) / shadow, 0, 1) ** 0.8 * dusk
    # a shadow keeps its lightness as it turns: its teal is as dark as it was
    teal = DEEP + (DUSK - DEEP) * np.clip(tone / 60, 0, 1.6)
    out[solid(out), :3] = np.clip((colour + (teal - colour) * share) * brightness, 0, 255)

    return out


def folded(pictures, colours=36):
    """Pictures of one kit in one palette, alpha 0 or 255."""
    for picture in pictures:
        picture[..., 3] = np.where(picture[..., 3] >= 128, 255.0, 0.0)
        picture[~solid(picture)] = 0
    palette = palette_of(pictures, colours)

    return [onto(picture, palette) for picture in pictures]
