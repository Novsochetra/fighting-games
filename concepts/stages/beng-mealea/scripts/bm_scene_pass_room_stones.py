"""What the rooms behind the gallery's doors are built of, as tones on their own ramp (bm_scene_pass_rooms.py)."""
import numpy as np

PIER = 12


def lintel(tones, row):
    for offset, tone in ((-1, 0.4), (0, 3.3), (1, 2.7), (2, 2.2), (3, 2.2), (4, 1.0), (5, 2.9), (6, 1.9), (7, 0.3), (8, 0.7)):
        tones[row + offset] = tone + 0.25 * (tones[row + offset] > 2)


def pier(tones, left, top, foot):
    """A square pillar: its left face in the light, a head and a base two pixels wider."""
    for x in range(PIER):
        tones[top:foot, left + x] = 3.9 if x < 2 else 2.9 - 0.3 * (x > 6) if x < PIER - 3 else 1.5

    tones[top:foot, left + PIER] = 0.5
    joints = range(top + 17, foot - 6, 19)
    for i, row in enumerate(joints):
        tones[row, left:left + PIER] = 1.1
        tones[row + 1, left:left + PIER - 3] += 0.6 * (i % 2)

    for first, last, tone in ((top, top + 3, 3.4), (top + 3, top + 4, 1.0), (top + 4, top + 7, 3.0), (top + 7, top + 8, 0.8), (foot - 6, foot - 5, 3.9), (foot - 5, foot, 2.6)):
        tones[first:last, left - 2:left + PIER + 2] = tone
        tones[first:last, left + PIER:left + PIER + 2] = 1.0


def framed(tones, opening):
    """The stone round one opening: a head and a jamb in shade, the other jamb and the sill two pixels of light."""
    middle, half, top, sill, _ = opening
    left, right = middle - half, middle + half
    tones[top - 7:sill + 4, left - 6:right + 6] = 2.3
    tones[top - 7, left - 6:right + 6] = 3.5
    tones[top - 7:sill + 4, right + 6] = 0.6
    tones[top - 3:top - 2, left - 3:right + 3] = 1.0
    tones[top - 2:top, left - 2:right + 2] = 0.5
    tones[top:sill, left - 2:left] = 0.7
    tones[top:sill, right:right + 2] = 4.9
    tones[top:sill, right + 2] = 1.2
    tones[sill:sill + 2, left - 4:right + 4] = 5.4
    tones[sill + 2:sill + 4, left - 4:right + 4] = (np.array([1.2, 0.6])[:, None])


def block(tones, left, top, wide, tall):
    tones[top:top + tall, left:left + wide] = 2.4
    tones[top:top + 2, left:left + wide - 1] = 4.3
    tones[top + 2:top + tall, left:left + 2] = 3.2
    tones[top + 2:top + tall, left + wide - 3:left + wide] = 1.2
    tones[top + tall - 1, left:left + wide] = 0.4
