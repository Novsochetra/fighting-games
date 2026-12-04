"""The Preah Vihear sky plates and each walking zone's far, middle, near and front layers.

Sizes follow prompts.md: a 21:9 painting scaled 0.3214 is 504 x 216 w; props are scaled so the
tallest of a sheet is the height prompts.md gives it. Far and middle layers stand on rows 170 and
182, near layers on row 189 (the road is row 184), and every layer leans toward its zone's air,
more toward its foot, so the near-black hero never stands against a dark mass. Front pieces stand
on the layer's last row and are drawn `offsetY` lower, so their cut feet stay under the screen.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from ramps import toward_ramps
from pv_cut import (
    best_period, column_pieces, crowned_top, rim_lit, rusted, standing_pieces, despeckled, faded_ends, fold, hazed, keyed, painting, resized, sheet_pieces,
    strip, trimmed,
)

WIDE = 504 / 1568
FAR_BASE = 172
MID_BASE = 182
NEAR_BASE = 189
FRONT_BASE = 215
# the light a front piece catches on its right edges
RIM = (244, 184, 96)
EDGE_RIM = (255, 176, 80)
# the Cliff Foot's far forest stands low, so the sky plate's escarpment with the temple on its
# rim stands over it
FOOT_FAR_BASE = 186
# the Cliff Foot's path is low: its middle and near layers stand on row 180
FOOT_BASE = 180
# a far layer's width: a 3-screen zone drifts it 170 w at 0.11
FAR_WIDTH = 554
# how far a layer's colours lean toward the build spec's ramps (greens always go to olive)
LAYER_LEAN = 0.2
# columns the sunset plate is turned by (left), so the sun stands over the lip in the arena, x ~290
EDGE_SUN_SHIFT = -36
# the pale, unsaturated air the Cliff Foot's far planes sink into, so its ground and fighters
# come forward of them (not toward orange: every plane was the same orange)
PALE = (232, 216, 184)
# the far forest is the painting's own lower right, three depths of dry crowns, cut along the
# line where its crowns meet the paler ones behind them
FOOT_FAR_BOX = (760, 430, 1568, 672)
AIR = {'foot': (240, 200, 144), 'stairs': (244, 184, 120), 'causeway': (244, 176, 112), 'edge': (242, 160, 96)}


def sky(name):
    image = painting(name).resize((504, 216), Image.Resampling.LANCZOS)

    image = no_pink(image.convert('RGBA'))
    if name == 'pv-sky-edge':
        image = hazed(image, 0.0, (246, 200, 144), ground=0.25, from_row=96, to_row=97, top=0)
        image = band_only(image, painting_sky(name), 96, 140)
        image = sun_moved(image, EDGE_SUN_SHIFT)

    return toward_ramps(fold(image, 48), strength=0.0).convert('RGB')


def sun_moved(image, shift):
    # the plate turned on itself so its sun sets over the lip, between the shelf and the pinnacle
    values = np.roll(np.asarray(image), shift, axis=1)

    return Image.fromarray(values, 'RGBA')


def painting_sky(name):
    return no_pink(painting(name).resize((504, 216), Image.Resampling.LANCZOS).convert('RGBA'))


def band_only(hazed_image, plain, top, bottom):
    # the haze kept only in rows top to bottom; above and below them the plate as painted
    out = plain.copy()
    out.paste(hazed_image.crop((0, top, 504, bottom)), (0, top))

    return out


def no_pink(image):
    # a sunset leans pink and violet: pink is folded to the light's orange, violet to slate
    values = np.asarray(image).astype(float)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    pink = (red > 150) & (blue > green + 25) & (red > blue)
    violet = (blue > red + 10) & (red > green + 15)
    values[pink, :3] = (242, 132, 60)
    values[violet, :3] = (42, 53, 80)

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def valleys(image, count, margin=40):
    # a band of things standing in a row, cut into `count` pieces where the fewest rows are painted
    fill = (np.asarray(image)[..., 3] > 0).sum(axis=0).astype(float)
    cuts = []
    for _ in range(count - 1):
        masked = fill.copy()
        masked[:margin], masked[-margin:] = np.inf, np.inf
        for cut in cuts:
            masked[max(0, cut - margin):cut + margin] = np.inf
        cuts.append(int(np.argmin(masked)))
    edges = [0, *sorted(cuts), image.width]

    return [trimmed(image.crop((left, 0, right, image.height))) for left, right in zip(edges, edges[1:])]


def scaled_to(pieces, tallest):
    scale = tallest / max(piece.height for piece in pieces)

    return [despeckled(trimmed(resized(piece, scale)), 12) for piece in pieces]


def solid_only(image, least=230, close=6):
    # a far painting's sky is a warm pink the key only half takes: what is not nearly solid goes,
    # and the nicks and holes that leaves in the hills' outline are closed again with their paint
    values = np.asarray(image).copy()
    solid = values[..., 3] >= least
    closed = ndimage.binary_fill_holes(ndimage.binary_closing(solid, np.ones((close, close)), iterations=2))
    values[..., 3] = np.where(closed, 255, 0)
    values[~closed] = 0

    return Image.fromarray(values, 'RGBA')


def longest_run_top(column):
    best, best_top, start = 0, len(column), None
    for y, solid in enumerate(list(column) + [False]):
        if solid and start is None:
            start = y
        elif not solid and start is not None:
            if y - start > best:
                best, best_top = y - start, start
            start = None

    return best_top


def grounded(image, smooth=9):
    # only the land itself: in each column the longest unbroken run of paint, its top line
    # smoothed, so no scrap of half-keyed sky hangs over the hills
    values = np.asarray(image).copy()
    solid = values[..., 3] > 0
    tops = ndimage.median_filter(np.array([longest_run_top(column) for column in solid.T]), size=smooth)
    rows = np.arange(solid.shape[0])[:, None]
    values[rows < tops[None, :]] = 0

    return Image.fromarray(values, 'RGBA')


def far_band(name, zone, haze=0.35, ground=0.25, tallest=None, top_rows=None):
    # a whole far painting keyed down to its land, one copy FAR_WIDTH wide, its foot on FAR_BASE;
    # the zone gives it a drift slow enough that its scroll never runs past its ends, which thin
    # out all the same
    land = trimmed(grounded(despeckled(solid_only(keyed(name)), 600)))
    if tallest:
        rows = min(land.height, round(tallest * land.width / FAR_WIDTH))
        land = land.crop((0, land.height - rows, land.width, land.height))
    band = resized(land, FAR_WIDTH / land.width)
    band = crowned_top(band) if tallest else band
    if top_rows:
        band = band.crop((0, 0, band.width, min(band.height, top_rows)))
    layer = run_down(strip(FAR_WIDTH, [(band, 0, FAR_BASE)]), FAR_BASE)
    layer = hazed(layer, haze, AIR[zone], ground=ground, from_row=90, to_row=180)

    return toward_ramps(fold(faded_ends(layer, 24), 48), LAYER_LEAN)


def crown_line(values, darkest=180, radius=9, smooth=5):
    # each column keeps the crowns from the foot up to where the light back trees begin; opened
    # with a disc, so a lone trunk or a sliver poking above them goes and a round crown stays
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    crowns = np.pad(0.3 * red + 0.59 * green + 0.11 * blue < darkest, radius + 2, mode='edge')
    ys, xs = np.ogrid[-radius:radius + 1, -radius:radius + 1]
    disc = xs * xs + ys * ys <= radius * radius
    crowns = ndimage.binary_opening(crowns, disc)[radius + 2:-radius - 2, radius + 2:-radius - 2]
    height = crowns.shape[0]
    tops = [height - int(np.argmin(column[::-1])) if not column.all() else 0 for column in crowns.T]

    tops = ndimage.median_filter(np.array(tops), size=smooth).astype(float)
    # nothing stands flat-topped above the crowns round it: a column higher than its smoothed
    # neighbourhood by more than a few rows is cut back to it
    return np.maximum(tops, ndimage.gaussian_filter1d(tops, 6) - 4).astype(int)


def painted_far():
    values = np.asarray(painting('pv-foot-far').crop(FOOT_FAR_BOX))
    rows = np.arange(values.shape[0])[:, None]
    alpha = np.where(rows >= crown_line(values.astype(float))[None, :], 255, 0).astype(np.uint8)
    half = np.asarray(resized(Image.fromarray(np.dstack([values, alpha]), 'RGBA'), WIDE)).copy()
    # a pale trunk, a sliver or a flat-topped block left standing over the crowns goes: the cover
    # is opened with a disc, so only round crowns stay
    ys, xs = np.ogrid[-5:6, -5:6]
    keep = ndimage.binary_opening(np.pad(half[..., 3] > 0, 6, mode='edge'), xs * xs + ys * ys <= 25)[6:-6, 6:-6]
    half[~keep] = 0
    half = trimmed(Image.fromarray(half, 'RGBA'))
    pieces_at = [(half, 0), (mirrored(half), half.width), (half, half.width * 2)]
    layer = strip(half.width * 3, [(piece, x, FOOT_FAR_BASE) for piece, x in pieces_at])
    layer = hazed(layer, 0.22, PALE, ground=0.2, from_row=110, to_row=FOOT_FAR_BASE)

    return toward_ramps(fold(faded_ends(layer, 24), 48), LAYER_LEAN)


def laid(width, pieces_at, base, zone, haze, ground=0.2, colours=48, end=32, rim=None):
    if rim:
        pieces_at = [(rim_lit(rusted(piece), rim), x) for piece, x in pieces_at]
    layer = strip(width, [(piece, x, base) for piece, x in pieces_at])
    layer = hazed(layer, haze, AIR[zone], ground=ground, from_row=110, to_row=200)
    layer = dissolved_foot(layer, base) if base < FRONT_BASE else layer

    return toward_ramps(fold(faded_ends(layer, end) if end else layer, colours), LAYER_LEAN)


def run_down(layer, base):
    # a far layer runs on off the screen's foot (its lowest row carried down), so an air gap shows
    # no foot of it at all
    values = np.asarray(layer).copy()
    values[base + 1:] = values[base]

    return Image.fromarray(values, 'RGBA')


BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


def dissolved_foot(layer, base, rows=14):
    # a layer's straight foot is hidden by the road, but an air gap shows it: it thins out in its
    # cover over its last rows instead
    values = np.asarray(layer).astype(float)
    ys = np.arange(values.shape[0], dtype=float)[:, None]
    values[..., 3] *= np.clip((base - ys) / rows, 0, 1)

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def mirrored(piece):
    return piece.transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def foot_layers():
    # build spec 1: kapok, tall dry tree, boulder stack, dead tree with its nest (the split boulder
    # with the fig is the trailhead piece); the rest shelter, the shrine boulder and dry bamboo
    # (the termite mound, the stall and the cart stand on the road as pieces); grass, a boulder
    # with a dead branch, a leaning stone post, a mossy boulder
    mid = scaled_to(standing_pieces('pv-foot-mid'), 136)
    near = scaled_to(standing_pieces('pv-foot-near', ground_rows=20), 110)
    front = scaled_to(standing_pieces('pv-foot-front', ground_rows=160, join=0), 30)

    return {
        'foot-far': painted_far(),
        'foot-mid': pale_foot(laid(700, [(mid[0], 40), (mid[2], 220), (mid[3], 380), (mid[4], 530)], FOOT_BASE, 'foot', 0.3)),
        'foot-near': laid(1000, [(near[0], 60), (near[2], 360), (near[5], 700)], FOOT_BASE, 'foot', 0.15),
        'foot-front': laid(1040, [(front[0], 20), (front[2], 560)], FRONT_BASE, 'foot', 0.0, 0.0, 40, 0, RIM),
    }


def pale_foot(layer):
    # the lower half of the Cliff Foot's middle trees sinks into the pale air
    return fold(hazed(layer, 0.0, PALE, ground=0.4, from_row=112, to_row=FOOT_BASE), 48)


def skies():
    return {'back-foot': sky('pv-sky-foot'), 'back-ridge': sky('pv-sky-ridge'), 'back-edge': sky('pv-sky-edge')}


def layers():
    import upper_layers

    return {**foot_layers(), **upper_layers.layers()}
