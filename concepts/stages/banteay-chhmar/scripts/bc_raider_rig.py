"""A raider as a puppet of parts cut from one painting, so that his body, clothes and tool stay the
same in every frame. Parts are turned and set down at the painting's own size, then the whole frame
is shrunk, so no pixel is smeared."""
import numpy as np
from PIL import Image, ImageDraw

from bc_pieces import grown
from bc_raider_cut import OUTLINE

CANVAS = (1400, 1000)
# the spot between the feet on the floor, in the canvas
ORIGIN = (700, 880)
RIM = 2


def mask_of(size, polygon):
    mask = Image.new('L', size)
    ImageDraw.Draw(mask).polygon([tuple(point) for point in polygon], fill=255)

    return np.asarray(mask) > 0


def crop_polygon(origin, scale, points):
    """Points read off a grid crop (`origin` its corner, `scale` its enlargement) in picture pixels."""
    return [(origin[0] + x / scale, origin[1] + y / scale) for x, y in points]


class Part:
    """A piece of a painting with a dark rim, `pivot` the point it turns round and `tip` the far
    end of its bone, both in the painting's pixels."""

    def __init__(self, pixels, mask, pivot, tip=None, rim=RIM):
        cut = pixels.copy()
        cut[~mask] = 0
        solid = cut[..., 3] > 0
        if rim:
            cut[grown(solid, rim) & ~solid] = (*OUTLINE, 255)
        rows, columns = np.nonzero(cut[..., 3])
        self.corner = (columns.min(), rows.min())
        self.image = Image.fromarray(cut[rows.min():rows.max() + 1, columns.min():columns.max() + 1])
        self.pivot = (pivot[0] - self.corner[0], pivot[1] - self.corner[1])
        self.tip = None if tip is None else (tip[0] - self.corner[0], tip[1] - self.corner[1])

    @property
    def angle(self):
        """The bone's angle on the screen, degrees clockwise from ahead."""
        return float(np.degrees(np.arctan2(self.tip[1] - self.pivot[1], self.tip[0] - self.pivot[0])))

    @property
    def length(self):
        return float(np.hypot(self.tip[0] - self.pivot[0], self.tip[1] - self.pivot[1]))

    def shaded(self, factor):
        """The same part in shade, as the limb on the far side is."""
        pixels = np.asarray(self.image).astype(float)
        pixels[..., :3] *= factor
        other = object.__new__(Part)
        other.__dict__.update(self.__dict__)
        other.image = Image.fromarray(pixels.clip(0, 255).astype(np.uint8))

        return other

    def flipped(self):
        other = object.__new__(Part)
        other.__dict__.update(self.__dict__)
        width = self.image.width
        other.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        other.pivot = (width - self.pivot[0], self.pivot[1])
        other.tip = None if self.tip is None else (width - self.tip[0], self.tip[1])

        return other

    def put(self, canvas, at, turn=0.0):
        """Sets the part on the canvas, its pivot at `at`, turned `turn` degrees clockwise."""
        layer = Image.new('RGBA', canvas.size)
        layer.paste(self.image, (int(round(at[0] - self.pivot[0])), int(round(at[1] - self.pivot[1]))))
        if turn:
            layer = layer.rotate(-turn, Image.NEAREST, center=(at[0], at[1]))
        canvas.alpha_composite(layer)

    def aim(self, canvas, at, angle):
        """Sets the part with its bone pointing `angle`; gives back where its tip came to lie."""
        self.put(canvas, at, angle - self.angle)

        return along(at, angle, self.length)


def along(at, angle, length):
    radians = np.radians(angle)

    return (at[0] + np.cos(radians) * length, at[1] + np.sin(radians) * length)


def blank():
    return Image.new('RGBA', CANVAS)


def spot(x, up):
    """A point of the canvas: `x` painted pixels ahead of the feet, `up` over the floor."""
    return (ORIGIN[0] + x, ORIGIN[1] - up)


def joint(start, end, first, second, forward):
    """The angles of a two-boned limb from `start` to `end`; `forward` says which way the middle
    joint bends: 1 a knee (ahead), -1 an elbow (behind and below)."""
    dx, dy = end[0] - start[0], end[1] - start[1]
    away = float(np.clip(np.hypot(dx, dy), abs(first - second) + 1e-3, first + second - 1e-3))
    base = np.degrees(np.arctan2(dy, dx))
    bend = np.degrees(np.arccos((first**2 + away**2 - second**2) / (2 * first * away)))
    upper = base - forward * bend
    middle = along(start, upper, first)
    reach = along(start, base, away)
    lower = np.degrees(np.arctan2(reach[1] - middle[1], reach[0] - middle[0]))

    return float(upper), float(lower)


def placed(figure, origin):
    """A whole painted pose moved on the canvas so that the painting's `origin` lies at ORIGIN."""
    canvas = blank()
    canvas.paste(Image.fromarray(figure), (ORIGIN[0] - origin[0], ORIGIN[1] - origin[1]))

    return canvas
