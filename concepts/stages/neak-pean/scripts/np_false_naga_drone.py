"""The False Naga's drones, into `assets/sprites/fx/falseNagaDrone.png`: ChatGPT's six drawings of
`chatgpt/rework/x-drone.png` as the painter left them, two of the strip's pixels to one of the world's.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_false_naga_drone.py
"""
from np_art import GAME
from np_false_naga_small import figures, small, strip

STEP, COLOURS = 5.36, 24
SIZE, HEART = (92, 60), (46, 30)
# the pupil of each on the painting, and how far ahead of the drone's middle and under it it lies: four strokes
# as it flies level, then it leaps up, and dives
PUPILS = [(373, 281.5), (883, 273), (1402.5, 271.5), (385.5, 736.5), (882.5, 625), (1405, 825.5)]
AHEAD = [(21, 0), (21, 0), (21, 0), (21, 0), (23, -14), (25, 10)]


def main():
    cut = small(figures('x-drone'), STEP, COLOURS, PUPILS)
    strip(cut, SIZE, HEART, AHEAD).save(GAME / 'sprites/fx/falseNagaDrone.png', optimize=True)
    print('falseNagaDrone', len(cut), SIZE, [pixels.shape[:2] for pixels, _ in cut])


if __name__ == '__main__':
    main()
