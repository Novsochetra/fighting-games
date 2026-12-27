"""One layer of the scene on its own pixels, and where on the road each of them is seen."""
import numpy as np
from PIL import Image

from pk_faults_lib import GAME, SCREEN, luma, rgb_of, shows, solid_of


class Layer:
    """one layer of the scene on its own pixels, with where on the road each of them comes by the screen's middle"""

    def __init__(self, zone, data):
        self.zone, self.name, self.plane = zone, data['name'], data['plane']
        self.file, self.parallax = data['file'], data['parallax']
        self.rgb = rgb_of(zone.folder / f"{data['strip']}.png")[: SCREEN[1]]
        self.solid = solid_of(self.rgb)
        self.light = luma(self.rgb)
        self.width = Image.open(GAME / self.file).width
        self.seen, self.world = self._seen()

    def _seen(self):
        height, width = self.solid.shape
        shown, shot = np.zeros((height, width)), np.zeros((height, width))
        world, off = np.full(width, -1), np.full(width, 1e9)
        for screen in self.zone.screens:
            for left, top in screen['places'].get(self.name, []):
                self._look(screen, (int(left), int(top)), (shown, shot, world, off))
        return shown / np.maximum(shot, 1) * self.solid, world

    def mark(self, screen, known):
        """sets the pixels of a screen that show this layer"""
        for left, top in screen['places'].get(self.name, []):
            left, top = int(left), int(top)
            x0, x1 = max(0, -left), min(self.solid.shape[1], SCREEN[0] - left)
            y0, y1 = max(0, -top), min(self.solid.shape[0], SCREEN[1] - top)
            if x1 > x0 and y1 > y0:
                place = (slice(y0 + top, y1 + top), slice(x0 + left, x1 + left))
                known[place] |= shows(self.rgb[y0:y1, x0:x1], screen['plain'][place]) & self.solid[y0:y1, x0:x1]

    def _look(self, screen, place, found):
        shown, shot, world, off = found
        left, top = place
        x0, x1 = max(0, -left), min(self.solid.shape[1], SCREEN[0] - left)
        y0, y1 = max(0, -top), min(self.solid.shape[0], SCREEN[1] - top)
        if x1 <= x0 or y1 <= y0:
            return
        part = screen['plain'][y0 + top : y1 + top, x0 + left : x1 + left]
        shown[y0:y1, x0:x1] += shows(self.rgb[y0:y1, x0:x1], part)
        shot[y0:y1, x0:x1] += 1
        columns = np.arange(x0, x1)
        away = np.abs(columns + left - SCREEN[0] // 2)
        nearer = away < off[x0:x1]
        world[x0:x1] = np.where(nearer, columns + left + screen['camera'], world[x0:x1])
        off[x0:x1] = np.minimum(off[x0:x1], away)
