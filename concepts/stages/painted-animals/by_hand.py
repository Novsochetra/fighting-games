"""Painted animals cleaned by hand in the Pixelize editor. Made this small, a painting's cut keeps its shape but not its
eye, its beak or the edge of its wings: those pixels are set again in the editor, over the cut, and the result is kept
in `by-hand/`, the poses of one animal side by side on canvases of one width.

    by_hand('crow', 3)      it sits, its wings up, its wings down
"""
from pathlib import Path

from PIL import Image

from painted_animals import trimmed

CLEANED = Path(__file__).parent / 'by-hand'


def by_hand(name, poses=1):
    strip = Image.open(CLEANED / f'{name}.png').convert('RGBA')
    wide = strip.width // poses

    return [trimmed(strip.crop((i * wide, 0, (i + 1) * wide, strip.height))) for i in range(poses)]
