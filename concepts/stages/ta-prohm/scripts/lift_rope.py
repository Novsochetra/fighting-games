"""The root lift's rope (lift-rope.png): a strip one turn long that repeats up from the knot, a
twisted root in the lift's own root colours, its strands parted by slanting seams and outlined as
its roots are. `python3 lift_rope.py`.
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[3] / 'apps/web/games/steel-and-dust/assets/backdrops/ta-prohm'
WIDTH, TURN = 6, 8
OUTLINE = (28, 25, 37, 255)
SEAM = (75, 49, 44, 255)
# across the rope, lit from the upper left: its left lightest, its right in shade
ACROSS = [(238, 215, 155, 255), (213, 168, 98, 255), (149, 109, 72, 255), (97, 85, 53, 255)]
# a strand runs a seam's width before the next: the seam climbs a column every two rows
SEAM_EVERY = 4


def main():
    rope = Image.new('RGBA', (WIDTH, TURN), OUTLINE)
    for y in range(TURN):
        for inner, colour in enumerate(ACROSS):
            on_seam = (inner + y // 2) % SEAM_EVERY == 0
            rope.putpixel((inner + 1, y), SEAM if on_seam else colour)

    rope.save(OUT / 'lift-rope.png')
    print('lift-rope', rope.size)


if __name__ == '__main__':
    main()
