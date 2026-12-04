"""The things laid on the tiles by hand (`dress/<name>.png`, world pixels, standing on their last
row): stones, dry grass and nests at the cliff's foot and on the edge, shrubs, broken blocks,
braziers, the arches and pillars of a hollow, the raiders' cache and the offerings, the prayer
cloth on its stone post and the grass that bends in the wind (each a strip of four frames).

Sheet pieces are named in their sheet's reading order. One of the raiders' cache is left out:
the hide stretched on its frame, which reads as a blank sign.
"""
import numpy as np
from PIL import Image

from ramps import rgb
from pv_cut import column_pieces, despeckled, fold, frames, resized, rim_lit, sheet_pieces, trimmed

COLOURS = 32
# sheet, name, scale (world pixels a painting pixel), the pieces left out
SHEETS = [
    ('pv-tile-foot-dress', 'foot', 0.1, ()),
    ('pv-tile-edge-dress', 'edge', 0.1, ()),
    ('pv-tile-shrubs', 'shrub', 0.09, ()),
    ('pv-tile-blocks-broken', 'rubble', 16 / 147, ()),
    ('pv-tile-braziers', 'brazier', 0.05, ()),
    ('pv-tile-story-raiders', 'cache', 0.1, (3,)),
    ('pv-tile-story-offerings', 'offering', 0.1, ()),
]
ARCH_SCALE = 16 / 193
STRAW = ['#5c5a2c', '#7a7434', '#b0622e', '#e8c060']
SLATE_GRASS = ['#1c2333', '#2a3550', '#3d4e6e']
EDGE_RIM = (242, 132, 60)
ANIMATED = [('pv-tile-life-cloth-post', 'cloth-post', 0.085), ('pv-tile-life-grass', 'grass', 0.046)]


def piece_files():
    out = {}
    for sheet, name, scale, left_out in SHEETS:
        for i, (_, piece) in enumerate(sheet_pieces(sheet, join=4)):
            if i not in left_out:
                out[f'{name}-{i}'] = fold(despeckled(trimmed(resized(piece, scale)), 3), COLOURS)

    for i, (_, piece) in enumerate(column_pieces('pv-tile-arches', min_fill=3)):
        out[f'arch-{i}'] = fold(trimmed(resized(piece, ARCH_SCALE)), COLOURS)

    return out


def animated_files():
    out = {}
    for sheet, name, scale in ANIMATED:
        cells = [despeckled(trimmed(resized(piece, scale)), 3) for _, piece in sheet_pieces(sheet, join=4)[:4]]
        width = max(cell.width for cell in cells) + 2
        height = max(cell.height for cell in cells)
        out[name] = fold(frames(cells, width, height), COLOURS)

    return out


def frame_files():
    # each animated strip as frames of one size (`grass-0` … `grass-3`, `cloth-post-0` …); the grass
    # small and straw-coloured (dark slate with a rim of the sunset on the Cliff Edge), and each
    # laid flat by a gust: its last frame pressed to half its height, leaning on
    out = {}
    for name, strip in animated_files().items():
        width = strip.width // 4
        for i in range(4):
            out[f'{name}-{i}'] = strip.crop((i * width, 0, (i + 1) * width, strip.height))
    for i in range(4):
        out[f'cloth-post-{i}'] = saffron_only(out[f'cloth-post-{i}'])
    tufts = grass_frames()
    for prefix, recolour in (('grass', straw), ('grass-dark', dark_rimmed)):
        frames_ = {f'{prefix}-{i}': recolour(tufts[f'grass-{i}']) for i in range(4)}
        frames_[f'{prefix}-flat'] = flattened(frames_[f'{prefix}-3'])
        out.update(frames_)

    return out


def flattened(tuft):
    pressed = tuft.resize((tuft.width, tuft.height // 2), Image.Resampling.NEAREST)
    flat = Image.new('RGBA', tuft.size)
    leaning = pressed.transform(pressed.size, Image.Transform.AFFINE, (1, -0.8, 0, 0, 1, 0))
    flat.alpha_composite(leaning, (0, tuft.height - pressed.height))

    return flat


def toned(tuft, tones):
    # each painted pixel takes the tone its brightness falls in, darkest at the base
    values = np.asarray(tuft).copy()
    solid = values[..., 3] > 0
    light = values[..., :3].astype(float).mean(axis=2)
    edges = np.quantile(light[solid], np.linspace(0, 1, len(tones) + 1)[1:-1]) if solid.any() else []
    index = np.digitize(light, edges)
    palette = np.array([rgb(tone) for tone in tones], dtype=np.uint8)
    values[solid, :3] = palette[index[solid]]

    return Image.fromarray(values, 'RGBA')


def straw(tuft):
    return toned(tuft, STRAW)


def dark_rimmed(tuft):
    return rim_lit(toned(tuft, SLATE_GRASS), EDGE_RIM, ring=0)


def saffron_only(cloth):
    # the strip is one saffron cloth: its pale second strip goes
    values = np.asarray(cloth).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    cream = (red > 200) & (green > 170) & (blue > 120) & (red - blue < 90)
    values[cream] = 0

    return Image.fromarray(values, 'RGBA')


def thin_kept(piece, height):
    # blades a painted pixel or two wide survive the scale: the cover is averaged and kept where
    # it is a third or more, instead of the hard cut that loses them
    values = np.asarray(piece.convert('RGBA')).astype(float)
    values[..., :3] *= values[..., 3:] / 255
    size = (max(1, round(piece.width * height / piece.height)), height)
    small = np.asarray(Image.fromarray(values.astype(np.uint8), 'RGBA').resize(size, Image.Resampling.BOX)).astype(float)
    cover = small[..., 3:] / 255
    small[..., :3] = np.where(cover > 0, small[..., :3] / np.maximum(cover, 1e-3), 0)
    small[..., 3] = np.where(cover[..., 0] > 0.33, 255, 0)

    return Image.fromarray(np.clip(small, 0, 255).astype(np.uint8), 'RGBA')


def grass_frames(height=13, base=0.1):
    # the four tufts without their stone plinth, one size, standing on their last row
    cells = []
    for _, piece in sheet_pieces('pv-tile-life-grass', join=4)[:4]:
        cut = piece.crop((0, 0, piece.width, round(piece.height * (1 - base))))
        cells.append(trimmed(thin_kept(cut, height)))
    width = max(cell.width for cell in cells)
    strip = fold(frames(cells, width, height), COLOURS)

    return {f'grass-{i}': strip.crop((i * width, 0, (i + 1) * width, height)) for i in range(4)}


def pieces():
    return {**piece_files(), **frame_files()}
