"""One of the False Naga's drones that leaps beside the raft in the old well, after the carp it drives up
(`ride/np-drone-back-*`): ChatGPT's drawings of `chatgpt/rework/x-drone.png` as they are, at each place of its
leap, and the crowns of water it breaks.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_false_naga_well.py
"""
import numpy as np
from PIL import Image

from np_false_naga_drone import PUPILS
from np_false_naga_small import figures, small
from np_rides_matter import saved
from np_water_pieces import crowns

STEP, COLOURS = 10.72, 18
SIZE, SURFACE = (80, 56), 46
LEVEL, LEAPS, DIVES = 0, 4, 5
# which drawing, and where its middle is, in each of the eight pictures
WAY = [(LEAPS, 22, 44), (LEAPS, 28, 30), (LEAPS, 34, 20), (LEVEL, 41, 15), (DIVES, 48, 21), (DIVES, 53, 34), (DIVES, 57, 48), None]
# (picture, column, which crown)
SPLASHES = [(0, 20, 2), (1, 20, 3), (6, 62, 2), (7, 62, 3)]


def main():
    drones = [Image.fromarray(pixels) for pixels, _ in small(figures('x-drone'), STEP, COLOURS, PUPILS)]
    crown = crowns()
    for i, place in enumerate(WAY):
        sheet = Image.new('RGBA', SIZE)
        if place:
            pose, x, y = place
            drone = drones[pose]
            sheet.paste(drone, (x - drone.width // 2, y - drone.height // 2))
            above = np.asarray(sheet).copy()
            above[SURFACE + 1:] = 0
            sheet = Image.fromarray(above)

        for at, x, look in SPLASHES:
            if at == i:
                sheet.alpha_composite(crown[look], (x - crown[look].width // 2, SURFACE + 1 - crown[look].height))

        saved(sheet.transpose(Image.Transpose.FLIP_LEFT_RIGHT), f'np-drone-back-{i}', 32)


if __name__ == '__main__':
    main()
