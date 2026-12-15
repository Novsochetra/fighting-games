"""The things a raider hides behind, the breakables, the tells and the decks of Koh Rong, cut to the
sizes the zone specs use (handoff.md): world pixels, foot on the last row. Each is leaned a little
toward its zone's air and catches the light on its right edges.
"""
import numpy as np
from PIL import Image

from kr_cut import AIR, RIM, array, despeckled, fold, glow, keyed, leaned, lit_right, no_pink, painting, picture, resized, sheet_pieces, trimmed


def found(name, join=6):
    return [piece for _, piece in sheet_pieces(name, join=join)]


def finished(piece, zone, lean=0.08, colours=32):
    piece = no_pink(despeckled(trimmed(piece), 8))

    return fold(lit_right(leaned(piece, AIR[zone], lean), RIM[zone], 0.35), colours)


def to_height(piece, height):
    return trimmed(resized(piece, height / trimmed(piece).height))


def to_width(piece, width):
    return trimmed(resized(piece, width / trimmed(piece).width))


def crop(name, box):
    return trimmed(keyed(name).crop(box))


def masked(piece, test):
    values = np.asarray(piece).copy()
    rows, cols = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    values[test(rows, cols)] = 0

    return trimmed(Image.fromarray(values, 'RGBA'))


def stacked(back, front, lift=0):
    # `front` standing before `back`, both on one foot line, centred
    width = max(back.width, front.width)
    height = max(back.height + lift, front.height)
    out = Image.new('RGBA', (width, height))
    out.alpha_composite(back, ((width - back.width) // 2, height - back.height - lift))
    out.alpha_composite(front, ((width - front.width) // 2, height - front.height))

    return out


# the piece of kr-boat-deck-props that is the heap of rolled sails
ROLLED_SAILS = 12


def no_boards(piece):
    # the sail's cream canvas showed behind the jars as blank boards: its pale pixels go
    values = np.asarray(piece).copy()
    cream = (values[..., :3].min(axis=2) > 150) & (values[..., 0] >= values[..., 2])
    values[cream] = 0

    return despeckled(trimmed(Image.fromarray(values, 'RGBA')), 20)


def side_by_side(left, right, overlap):
    # `right` standing in front of `left`'s right side, both on one foot line
    width = left.width + right.width - overlap
    height = max(left.height, right.height)
    out = Image.new('RGBA', (width, height))
    out.alpha_composite(left, (0, height - left.height))
    out.alpha_composite(right, (width - right.width, height - right.height))

    return out


def beached_boat():
    # the boat alone is long and low: rolled sails heaped behind it make a wall a man can crouch at
    boat = to_width(found('kr-obstacles-beach')[0], 82)
    rolls = to_height(found('kr-boat-deck-props')[ROLLED_SAILS], 36)

    return stacked(stacked(rolls, rolls.transpose(Image.Transpose.FLIP_LEFT_RIGHT), 0), boat, 6)


def tarred_top(piece, rows=11, slate=(52, 60, 70)):
    # the pale ghost crab sat on the pale tarp and read as its knot (round 7, row 16): the tarp's
    # top, where it sits, is a fold of tarred canvas, dark and wet, its pale weave showing at the edge
    values = array(piece)
    pale = values[..., :3].mean(axis=2) > 110
    top = np.zeros(pale.shape, bool)
    top[:rows] = True
    fold_ = pale & top
    values[fold_, :3] = values[fold_, :3] * 0.35 + np.array(slate) * 0.65
    edge = fold_ & ~np.pad(fold_, ((1, 0), (0, 0)))[:-1, :]
    values[edge, :3] += (np.array((150, 140, 120)) - values[edge, :3]) * 0.5

    return picture(values)


def covers():
    beach, village, pier = found('kr-obstacles-beach'), found('kr-obstacles-village'), found('kr-obstacles-pier')
    hill = found('kr-obstacles-hill')
    sail_jars = village[1]
    sail = masked(sail_jars, lambda y, x: (x > 420) & (y > 300))
    jars = no_boards(trimmed(sail_jars.crop((410, 280, sail_jars.width, sail_jars.height))))
    fig, leanto = (trimmed(hill[0].crop(box)) for box in ((0, 0, 320, 333), (320, 0, 690, 333)))
    cargo = to_height(found('kr-boat-deck-props')[ROLLED_SAILS], 40)

    return {
        'hide-boat': finished(beached_boat(), 'beach'),
        'hide-hut': finished(to_height(beach[2], 50), 'beach'),
        'hide-boulder': sunlit(finished(to_height(beach[1], 46), 'beach')),
        'hide-traps': finished(to_height(village[0], 46), 'village'),
        'hide-sail': finished(to_height(sail, 50), 'village'),
        'hide-jars': finished(side_by_side(to_height(jars, 42), to_height(jars, 36).transpose(Image.Transpose.FLIP_LEFT_RIGHT), 14), 'village'),
        'hide-crates': tarred_top(finished(side_by_side(to_height(pier[0], 46), to_height(pier[4], 22), 4), 'pier')),
        'hide-barrels': finished(to_height(pier[1], 42), 'pier'),
        'hide-shed': finished(to_height(pier[3], 52), 'pier'),
        'hide-fig': finished(to_height(fig, 46), 'hill'),
        'hide-leanto': finished(to_height(leanto, 42), 'hill'),
        'hide-banana': finished(to_height(hill[4], 50), 'hill'),
        'hide-casks': finished(to_height(hill[5], 42), 'hill'),
        'hide-cargo': finished(cargo, 'cove'),
    }


FRAME = (48, 30)
# (sheet, whole piece, broken piece, height of the whole thing in world pixels), in the order the
# coder's frames are: rain jar, fish crate, coconut basket, cask
BREAKABLES = [
    ('kr-breakables-b', 0, 4, 22),
    ('kr-breakables-a', 0, 2, 16),
    ('kr-breakables-b', 1, 5, 16),
    ('kr-breakables-a', 1, 3, 20),
]


def breakables():
    out = Image.new('RGBA', (FRAME[0] * 8, FRAME[1]))
    frames = []
    for name, whole, broken, height in BREAKABLES:
        pieces = found(name, 3)
        scale = height / trimmed(pieces[whole]).height
        frames += [finished(trimmed(resized(pieces[i], scale)), 'pier', 0.12) for i in (whole, broken)]
    for i, frame in enumerate(frames):
        frame.thumbnail(FRAME)
        out.alpha_composite(frame, (i * FRAME[0] + (FRAME[0] - frame.width) // 2, FRAME[1] - frame.height))

    return fold(out, 48)


def gull_grey(piece):
    values = array(piece)
    grey = values[..., :3].mean(axis=2, keepdims=True)
    values[..., :3] = grey * np.array([0.92, 0.98, 1.04]) + 30

    return picture(np.clip(values, 0, 255))


def firefly(name_index, width):
    lights = glow('kr-fx-fireflies', 0.12)
    pieces = [piece for _, piece in sheet_pieces('kr-fx-fireflies', join=8, source=lights)]
    piece = pieces[name_index % len(pieces)]

    return trimmed(resized(piece, width / piece.width))


def backed(light, pad=3, alpha=150):
    # the fireflies are pale gold, and the fig boulder they rise from is pale too: a soft dark
    # shade under them, darkest where they cluster, so they read on any cover
    values = array(light)
    height, width = values.shape[:2]
    out = np.zeros((height + 2 * pad, width + 2 * pad, 4))
    ys, xs = np.mgrid[0:out.shape[0], 0:out.shape[1]]
    reach = 1 - (((xs - out.shape[1] / 2) / (out.shape[1] / 2)) ** 2 + ((ys - out.shape[0] / 2) / (out.shape[0] / 2)) ** 2)
    out[..., :3] = (10, 24, 28)
    out[..., 3] = np.clip(reach, 0, 1) ** 0.6 * alpha
    inner = out[pad:pad + height, pad:pad + width]
    cover = values[..., 3:] / 255
    inner[..., :3] = values[..., :3] * cover + inner[..., :3] * (1 - cover)
    inner[..., 3] = np.maximum(inner[..., 3], values[..., 3])

    return picture(out)


def tells():
    shore, wings = found('kr-life-shore', 4), found('kr-life-wings', 4)
    crab = crab_frames([finished(to_width(shore[i], 14), 'beach', 0.04) for i in (0, 3)])
    gull = finished(to_width(wings[10], 13), 'village', 0.05)
    flight = [finished(to_width(gull_grey(wings[i]), 16), 'village', 0.05) for i in (0, 2)]

    frames = {
        'crab': crab,
        'gull': [gull, gull.transpose(Image.Transpose.FLIP_LEFT_RIGHT), *flight],
        'firefly': [firefly(0, 14), firefly(1, 14), firefly(4, 18), firefly(5, 20)],
    }

    frames['crabpale'] = [pale_crab(frame) for frame in frames['crab']]

    return {f'{name}-{i}': frame for name, row in frames.items() for i, frame in enumerate(one_size(row))}


def pale_crab(frame):
    # the pier's ghost crab: pale shell under the moon and a dark outline, so it reads on the dark
    # tarred barrels (round 3: the coconut crab was dark on dark there)
    values = array(frame)
    solid = values[..., 3] > 0
    lum = values[..., :3].mean(axis=2)
    share = (lum - lum[solid].min()) / max(1, np.ptp(lum[solid]))
    dark, light = np.array([150, 132, 110]), np.array([238, 228, 204])
    values[solid, :3] = dark + (light - dark) * share[solid, None]
    grown = np.pad(solid, 1)
    around = (grown[:-2, 1:-1] | grown[2:, 1:-1] | grown[1:-1, :-2] | grown[1:-1, 2:]) & ~solid
    values[around, :3] = (26, 22, 24)
    values[around, 3] = 255

    return picture(values)


def crab_frames(poses):
    # the coconut crab low, then reared with its claws up and 3 px to the side, so the twitch reads
    low, reared = poses
    width, height = max(low.width, reared.width) + 3, max(low.height, reared.height)
    out = []
    for pose, shift in ((low, 0), (reared, 3)):
        canvas = Image.new('RGBA', (width, height))
        canvas.alpha_composite(pose, (shift, height - pose.height))
        out.append(canvas)

    return out


def one_size(row):
    # a tell's frames swap in place, so they share one canvas, each standing on its foot, centred
    width, height = max(frame.width for frame in row), max(frame.height for frame in row)
    out = []
    for frame in row:
        canvas = Image.new('RGBA', (width, height))
        canvas.alpha_composite(frame, ((width - frame.width) // 2, height - frame.height))
        out.append(canvas)

    return out


def lighthouse():
    # take a: its tower stands straighter; pale walls on magenta, so purekey's fringe is folded off
    tower = no_pink(despeckled(trimmed(keyed('kr-lighthouse')), 40))

    return finished(to_height(tower, 236), 'hill', 0.12, 40)


def boulders():
    # the beach's giant boulders laid over the sand blocks the boulder steps are built of, each
    # flat top on its step's walk line: the tall cracked one (+32), the stack (+56)
    found = [piece for _, piece in sheet_pieces('kr-tile-beach-boulders', join=6)]
    from pv_cut import standing_pieces

    palms = [mounded_off(piece) for piece in standing_pieces('kr-beach-mid', ground_rows=90)]

    # tall enough to stand from their step's walk line down past the screen's bottom: their own
    # rock is the foot, no fill rectangle shows under them
    pair = side_by_side(to_height(found[1], 72), to_height(found[3], 64), 12)

    return {
        'beach-rock-pair': sunlit(finished(pair, 'beach', 0.1, 40)),
        'beach-rock-tall': sunlit(finished(to_height(found[1], 96), 'beach', 0.1, 40)),
        'set-palms': finished(to_height(palms[0], 132), 'beach', 0.12, 48),
        'set-join-tree': footless(finished(to_height(casuarina(), 250), 'beach', 0.2, 48)),
        'set-young-palms': finished(to_height(palms[3], 96), 'beach', 0.12, 48),
    }


SUN = (255, 178, 104)


def casuarina():
    # the tree alone: the one piece of the crop joined to its trunk (a rectangle cut off the rest
    # stood as a ruled line and a pale upright edge, round 6, rows 1 and 2), its painted needles
    # sharpened toward the game's pixel (row 3)
    from PIL import ImageFilter
    from scipy import ndimage

    tree = keyed('kr-beach-mid').crop((640, 0, 1006, 672))
    values = np.asarray(tree).copy()
    without_boat(values)
    labels, _ = ndimage.label(values[..., 3] > 0)
    sizes = np.bincount(labels.ravel())
    sizes[0] = 0
    values[labels != sizes.argmax(), 3] = 0
    sharp = tree.convert('RGB').filter(ImageFilter.UnsharpMask(radius=2, percent=120, threshold=2))
    values[..., :3] = np.asarray(sharp)

    return mounded_off(trimmed(Image.fromarray(values, 'RGBA')))


def without_boat(values):
    # the hauled-up boat beside the tree touched its boughs, so it came along cut on a ruled line,
    # floating over the punts at the join (round 7, row 1): everything right of the boughs' reach
    # below the boat's rail goes, and in the boughs' last columns whatever is not needles
    rows, cols = np.mgrid[0:values.shape[0], 0:values.shape[1]]
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    needles = (green >= red * 0.78) & (green > blue)
    values[(cols >= 228) & (rows >= 440), 3] = 0
    values[(cols >= 212) & (rows >= 470) & ~needles, 3] = 0
    # and the bright rims of the two big boulders left of it, which the crop's edge cut on a ruled
    # pale line (round 7, row 12); the small boulder's shaded left side gets a ragged edge
    bright = values[..., :3].astype(int).mean(axis=2) > 120
    values[(cols < 16) & (rows >= 430) & bright, 3] = 0
    rag = np.convolve(np.random.default_rng(5).integers(0, 7, values.shape[0]), np.ones(5) / 5, mode='same')
    values[(cols < rag[:, None]) & (rows >= 430), 3] = 0


def mounded_off(piece, rows=34):
    # the mid layer's palms stand on a painted strip of sand: on the play plane they stand on ours
    return trimmed(piece.crop((0, 0, piece.width, piece.height - rows)))


def sunlit(piece):
    # granite in the low sun: warmed toward the dusk's gold, with an orange rim down its right side
    warm = leaned(piece, (214, 150, 96), 0.28)
    values = array(warm)
    solid = values[..., 3] > 0
    for shift in (1, 2):
        edge = solid & ~np.pad(solid, ((0, 0), (0, shift)))[:, shift:]
        values[edge, :3] += (np.array(SUN) - values[edge, :3]) * (0.7 if shift == 1 else 0.35)

    return fold(picture(values), 40)


def footless(tree, strip=6, trunk_end=78):
    # the casuarina's painted ground strip (it floated over the sand and ran past the tree's end,
    # round 5, row 6) cut off: the picture ends where the trunk and the boulder meet the ground
    values = array(tree)[:-strip]
    values[-3:, trunk_end:, 3] = 0

    return picture(values)


def set_pieces():
    from pv_cut import standing_pieces

    near = [trimmed(piece) for piece in standing_pieces('kr-village-near', ground_rows=40)]
    pier = [piece for _, piece in sheet_pieces('kr-pier-near', join=2, source=above('kr-pier-near', 562))]

    return {
        'set-house': finished(to_height(near[0], 70), 'village'),
        'set-squid-rack': finished(to_height(near[1], 40), 'village'),
        'set-davits': finished(to_height(near[2], 44), 'village'),
        'set-net-bench': finished(to_height(near[3], 22), 'village'),
        'set-float-frame': finished(to_height(near[4], 58), 'village'),
        'set-crane': finished(to_height(pier[1], 96), 'pier'),
        'set-lighthouse': lighthouse(),
        'set-gate': finished(to_height(found('kr-endwall')[0], 58), 'village'),
        'set-join-house': finished(to_height(standing_pieces('kr-village-mid', ground_rows=40)[0], 240), 'village', 0.25, 48),
        'set-hatch': finished(to_width(found('kr-boat-deck-props')[1], 30), 'village'),
        'set-awning': finished(to_height(pier[2], 40), 'village'),
        'set-crates': finished(crate_pile(), 'village'),
    }


# the sheet of things a raider throws aside as he leaps (kr-obstacles-sprung), in its order
SPRUNG = [('sprung-tarp', 22), ('sprung-traps', 30), ('sprung-sail', 34), ('sprung-mat', 24), ('sprung-barrel', 16),
          ('sprung-frame', 28), ('sprung-leaves', 24)]


def sprung():
    pieces = found('kr-obstacles-sprung')

    out = {name: finished(to_height(piece, height), 'pier', 0.08) for (name, height), piece in zip(SPRUNG, pieces)}
    # the traps fly in the stack's own tarred navy; the lean-to throws its tarp, not a frame
    out['sprung-traps'] = fold(leaned(out['sprung-traps'], (26, 44, 62), 0.6), 32)
    out['sprung-frame'] = out['sprung-tarp'].transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    out['sprung-leaves'] = ramp_matched(out['sprung-leaves'], covers()['hide-banana'])

    return out


def waterfall():
    # the gully's fall, drawn at the game's pixel with a broken edge and a foot of spray (kr_water.py)
    import kr_water

    return kr_water.waterfall()


def ramp_matched(piece, reference):
    # each pixel takes the reference's colour at the same rank of brightness: the banana clump's
    # flying leaves in the clump's own teal greens
    values = array(piece)
    ref = array(reference)
    solid = values[..., 3] > 0
    tones = ref[ref[..., 3] > 0][:, :3]
    tones = tones[np.argsort(tones.mean(axis=1))]
    lum = values[..., :3].mean(axis=2)
    ranks = np.argsort(np.argsort(lum[solid]))
    values[solid, :3] = tones[(ranks * (len(tones) - 1) / max(1, ranks.max())).astype(int)]

    return picture(values)


def crate_pile():
    # three of the pier's empty crates, two on the deck and one on them
    crate = to_width(found('kr-tile-pier-dress-b', 4)[1], 15)
    out = Image.new('RGBA', (31, crate.height * 2))
    out.alpha_composite(crate, (0, crate.height))
    out.alpha_composite(crate.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (16, crate.height))
    out.alpha_composite(crate, (8, 0))

    return out


def above(name, row):
    values = np.asarray(keyed(name)).copy()
    values[row:] = 0

    return Image.fromarray(values, 'RGBA')


# the ship's two ends and its masts (kr-tile-boat-ends, kr-boat-masts): the junk painting came with
# rope ladders in its rigging, so the ship is built from these. Each end is cut 12 rows under its
# main deck line, where the sea strip covers the rest; DECK_ROWS are those lines on the sheet
SHIP_SCALE = 0.18
DECK_ROWS = {0: 250, 1: 252}
UNDER_DECK = 12


def ship_end(index):
    piece = [found for _, found in sheet_pieces('kr-tile-boat-ends', join=4)][index]
    cut = DECK_ROWS[index] + round(UNDER_DECK / SHIP_SCALE)
    piece = trimmed(piece.crop((0, 0, piece.width, cut)))

    return finished(resized(piece, SHIP_SCALE), 'cove', 0.1, 40)


STERN_BAND = 33


def without_band(stern):
    # the curved stern keeps its rails and its own planks; the band of darker planks under them with
    # a straight end lay on the hull's face as a block (round 9, row 10): it goes, rows kept clear so
    # the piece still stands where it did
    values = array(stern)
    values[STERN_BAND:, :, 3] = 0

    return picture(values)


def masts():
    found = [piece for _, piece in sheet_pieces('kr-boat-masts', join=4)]

    # the moon catches every spar and rope on its right side only (round 3: a pale line ran down
    # both sides of every rope, so the rig read as cut out)
    from kr_rim import right_rim

    moonlit = lambda piece: fold(shaded_left(right_rim(piece)), 40)  # noqa: E731

    return {
        'ship-mast-main': moonlit(topped_mast(finished(to_height(found[0], 190), 'cove', 0.12, 40))),
        'ship-mast-fore': moonlit(finished(to_height(found[1], 140), 'cove', 0.12, 40)),
    }


MAST_CUT = 28
FINIAL = ((38, 30, 28), (120, 92, 60), (196, 170, 120))
PENNANT = ((112, 40, 30), (168, 64, 42))


def topped_mast(piece):
    # its topmast ran off the top of the Cove's screen and stood there on a straight line, which
    # showed in the grotto lip's gaps on the lamp lift (round 7): it ends MAST_CUT rows lower in a
    # turned cap and a small pennant streaming toward the moon
    values = array(piece)[MAST_CUT:]
    solid = values[..., 3] > 0
    middle = int(np.argmax(solid.sum(axis=0)))
    # the stays that ran up to the cut masthead go, down to the yard
    yard = int(np.argmax(solid.sum(axis=1) > 30))
    columns = np.arange(values.shape[1])[None, :]
    values[:yard][(np.abs(columns - middle) > 3).repeat(yard, axis=0), 3] = 0
    cap = np.zeros((4, values.shape[1], 4))
    cap[3, middle - 1:middle + 2] = (*FINIAL[1], 255)
    cap[2, middle - 1:middle + 2] = (*FINIAL[0], 255)
    cap[2, middle + 1] = (*FINIAL[2], 255)
    cap[1, middle] = (*FINIAL[1], 255)
    cap[0, middle] = (*FINIAL[2], 255)
    for i in range(7):
        cap[1 + (i // 3) % 2, middle + 1 + i] = (*PENNANT[i % 2], 255)
    values = np.concatenate([cap, values])

    return picture(values)


def shaded_left(piece):
    # the shrouds and the mast's own edge on its left, away from the moon, go dark: a pale line ran
    # down both sides of the left mast (round 7, row 17)
    values = array(piece)
    solid = values[..., 3] > 0
    axis = int(np.argmax(solid.sum(axis=0)))
    columns = np.arange(values.shape[1])[None, :]
    # the shrouds left of the mast keep no moonlit rim of their own
    pale = values[..., :3].mean(axis=2) > 120
    values[pale & (columns < axis - 1), :3] *= 0.45
    # and the shrouds themselves, wherever a row left of the mast holds only rope, a step darker
    left = solid & (columns < axis - 2)
    ropes = left & (left.sum(axis=1) <= 4)[:, None]
    values[ropes, :3] *= 0.6

    return picture(values)


# the junk painting's stern castle (rails, deckhouse, lantern, stern windows), clear of its rope
# ladders and of the ladder-like rudder post under it; its raised deck lies STERN_DECK rows down
STERN_BOX = (30, 255, 410, 520)
STERN_WIDTH = 72


def junk_stern():
    stern = trimmed(keyed('kr-junk').crop(STERN_BOX))

    return finished(to_width(stern, STERN_WIDTH), 'cove', 0.1, 40)


def quay(width=72):
    # the keeper's stone quay under the end door: two courses of the hill's cut stone and a kerb
    band = trimmed(resized(keyed('kr-tile-hill-under'), 16 / 96))
    alpha = np.asarray(band.getchannel('A')) > 0
    top = next(y for y in range(band.height) if alpha[y].mean() > 0.95)
    course = band.crop((0, top, width, top + 16))
    out = Image.new('RGBA', (width, 34))
    out.alpha_composite(course, (0, 2))
    out.alpha_composite(leaned(course, (14, 30, 38), 0.35), (0, 18))
    values = array(out)
    values[0:2, :, :3] = (150, 170, 176)
    values[0:2, :, 3] = 255

    return finished(picture(values), 'cove', 0.05, 32)


# the ship's far rail along the main deck, in the stern castle's own paint: a pale moonlit cap on
# tarred posts with a rope run between them, so the deck reads as a ship's and not a pier's
RAIL = {'cap': (126, 186, 206), 'cap_shade': (52, 92, 112), 'post': (58, 40, 34), 'post_lit': (104, 74, 52), 'rope': (150, 120, 78)}


def ship_rail(width=144, height=13, step=12):
    values = np.zeros((height, width, 4))
    for x in range(1, width - 1, step):
        values[2:, x:x + 2, :3] = RAIL['post']
        values[2:, x + 1, :3] = RAIL['post_lit']
        values[2:, x:x + 2, 3] = 255
    for x in range(width):
        sag = round(2 * np.sin(np.pi * (x % step) / step))
        values[6 + sag, x, :3], values[6 + sag, x, 3] = RAIL['rope'], 255
    values[0, :, :3], values[1, :, :3] = RAIL['cap'], RAIL['cap_shade']
    values[0:2, :, 3] = 255

    return picture(values)


# the junk painting's forecastle and prow, clear of the shrouds behind it; its deck lies BOW_DECK
# rows under the picture's top
BOW_BOX = (980, 300, 1400, 560)
BOW_WIDTH = 72


def junk_bow():
    bow = trimmed(keyed('kr-junk').crop(BOW_BOX))

    return finished(to_width(bow, BOW_WIDTH), 'cove', 0.1, 40)


END_SCALE = 0.136


def hull_end(index):
    piece = [found for _, found in sheet_pieces('kr-tile-boat-ends', join=4)][index]
    cut = DECK_ROWS[index] + round(UNDER_DECK / END_SCALE)

    return replanked(finished(resized(trimmed(piece.crop((0, 0, piece.width, cut))), END_SCALE), 'cove', 0.1, 40))


# the end pieces' hull starts on this row: above it the castle, the lantern and the bowsprit stay
# as they were painted
HULL_ROW = 33


def replanked(shape):
    # the hull under the rail planked anew in the kit's strakes (kr_kits.py), each strake
    # following the end's own curve, one tone its whole length (round 3: short painted planks)
    from kr_kits import HULL, STRAKE_TONES

    values = array(shape)
    solid = values[..., 3] > 40
    for x in range(values.shape[1]):
        rows = [y for y in range(HULL_ROW, values.shape[0]) if solid[y, x]]
        for y in rows:
            values[y, x, :3] = strake_pixel(y - HULL_ROW, HULL, STRAKE_TONES)
        if rows:
            values[rows[-1], x, :3] = HULL['seam']
    hull = solid.copy()
    hull[:HULL_ROW] = False
    edge = hull & ~np.pad(hull, ((0, 0), (0, 1)))[:, 1:]
    values[edge, :3] += (np.array([150, 190, 204]) - values[edge, :3]) * 0.45

    return picture(values)


def strake_pixel(depth, hull, tones):
    # the rail cap's two moonlit rows, the dark wale with its lit lip, then strakes of four rows
    if depth < 2:
        return hull['cap'][depth]
    if depth < 5:
        return hull['wale'][2] if depth == 2 else hull['wale'][0]

    row = (depth - 5) % 4
    tone = np.array(hull['planks'][tones[((depth - 5) // 4) % len(tones)]])

    return hull['seam'] if row == 3 else np.minimum(tone * 1.16, 255) if row == 0 else tone


def ship():
    return {'ship-stern-hull': without_band(hull_end(0)), 'ship-bow-hull': hull_end(1),'ship-rail': ship_rail(), 'ship-stern': junk_stern(), 'ship-bow': junk_bow(), 'ship-quay': quay(), **masts()}
