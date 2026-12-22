"""What burns on the hill: torch, lamps, candles and the raiders' cooking fires, four frames each,
and the warm light each one throws on its own piece."""
import numpy as np
from PIL import Image

from pd_dress_hill_lift import finished, lift, shadowed

FIRE = {'o': (236, 122, 34), 'y': (252, 190, 66), 'w': (255, 244, 190)}
CANDLE = [
    [' o ', ' o ', 'oyo', 'ywy', ' w '],
    ['   ', ' o ', 'oyo', 'ywy', ' w '],
    ['  o', ' o ', ' yo', 'ywy', ' w '],
    ['   ', 'o  ', 'oy ', 'ywo', ' w '],
]
LAMP = [
    ['  o  ', '  o  ', ' oyo ', ' oyy ', 'oywyo', ' ywy '],
    ['     ', '  o  ', '  yo ', ' oyo ', 'oywyo', ' ywy '],
    ['   o ', '  oo ', ' oyy ', ' oyyo', ' ywyo', ' ywy '],
    ['     ', ' o   ', ' oy  ', 'oyyo ', 'oywy ', ' ywy '],
]


def flame_picture(rows):
    pixels = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != ' ':
                pixels[y, x] = (*FIRE[letter], 255)

    return Image.fromarray(pixels)


def painted_flames(first, width):
    """Four frames of the painted flame, each on one canvas, foot to foot."""
    flames = [lift('fx-flame', first + i, width) for i in range(4)]
    wide, tall = max(flame.width for flame in flames), max(flame.height for flame in flames)
    out = []
    for flame in flames:
        canvas = Image.new('RGBA', (wide, tall))
        canvas.alpha_composite(flame, ((wide - flame.width) // 2, tall - flame.height))
        out.append(canvas)

    return out


def warmed(picture, x, y, reach, strength=0.55):
    """Firelight on the piece itself, fading out over `reach` pixels from (x, y)."""
    pixels = np.asarray(picture).astype(float)
    ys, xs = np.mgrid[0 : pixels.shape[0], 0 : pixels.shape[1]]
    away = np.hypot(xs - x, (ys - y) * 1.2)
    share = np.round(np.clip(1 - away / reach, 0, 1) * 4) / 4 * strength
    glow = np.array([236, 122, 44], float)
    level = 0.25 + pixels[..., :3].max(-1) / 255
    pixels[..., :3] += (glow * np.minimum(level, 1)[..., None] - pixels[..., :3] * 0.35) * share[..., None]
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8))


def burning(picture, wicks, flames, room, behind=False):
    """Four frames: a flame's foot on every wick (x, y), each on a beat of its own. The picture grows
    `room` rows at its top."""
    pictures = [flame if isinstance(flame, Image.Image) else flame_picture(flame) for flame in flames]
    frames = []
    for beat in range(4):
        frame = Image.new('RGBA', (picture.width, picture.height + room))
        if not behind:
            frame.alpha_composite(picture, (0, room))

        for i, (x, y) in enumerate(wicks):
            flame = pictures[(beat + i * 3) % 4]
            left, top = x - flame.width // 2, y + room - flame.height + 1
            frame.alpha_composite(flame, (max(left, 0), max(top, 0)), (max(-left, 0), max(-top, 0)))

        if behind:
            frame.alpha_composite(picture, (0, room))
        frames.append(frame)

    return frames


def doused(picture, box):
    """The painted flame goes, for one that moves."""
    pixels = np.asarray(picture).copy()
    left, top, right, bottom = box
    pixels[top:bottom, left:right] = 0

    return Image.fromarray(pixels)


def set_alight(piece, zone, wicks, flames, room, warm=0.3):
    """Finishes a piece and lights it. `wicks` are counted in the lifted picture."""
    done = finished(piece, zone, share=0.3)
    dropped = piece.height - done.height
    spots = [(x, y - dropped) for x, y in wicks]
    for x, y in spots:
        done = warmed(done, x, y, 9, warm)

    return [shadowed(frame, zone) for frame in burning(done, spots, flames, room)]


def niche():
    """The quarry's candle niche: its black hollow is lit by its own candles."""
    piece = finished(lift('foot-near', 4, 36, 20), 'cut', stone=True)
    pixels = np.asarray(piece).copy()
    ys, xs = np.mgrid[0 : pixels.shape[0], 0 : pixels.shape[1]]
    hollow = (pixels[..., :3].max(-1) < 60) & (xs > 9) & (xs < 26) & (ys > 8) & (ys < 27)
    away = np.hypot(xs - 12, ys - 21)
    for limit, colour in ((99, (52, 20, 16)), (11, (76, 30, 20)), (7, (108, 46, 26)), (4, (146, 70, 34))):
        pixels[hollow & (away < limit)] = (*colour, 255)

    pixels[18:22, 11] = pixels[17:20, 13] = (*(76, 30, 20), 255)
    lit = warmed(Image.fromarray(pixels), 13, 20, 12, 0.3)

    return [shadowed(frame, 'cut') for frame in burning(lit, [(11, 21), (13, 19)], CANDLE, 0)]


def cooking_pot():
    piece = finished(lift('dress-raiders-r2', 1, 38), 'raid')
    lit = warmed(piece, 19, 21, 14, 0.5)

    return [shadowed(frame, 'raid') for frame in burning(lit, [(19, 26)], painted_flames(4, 13), 0, behind=True)]


def fires():
    lamp = lift('tile-terrace-dress-r2b', 4, 14)

    return {
        'cut-niche': niche(),
        'cave-torch': set_alight(lift('tile-cave-dress', 4, 10), 'cave', [(5, 2)], painted_flames(0, 7), 12, 0.6),
        'cave-candle': set_alight(lift('tile-cave-dress', 5, 11), 'cave', [(4, -1)], CANDLE, 5),
        'terrace-lamp': set_alight(doused(lamp, (9, 0, 14, 4)), 'terrace', [(11, 3)], LAMP, 6),
        'raid-pot': cooking_pot(),
    }
