"""Build the Tonle Sap's play-plane sprites from the concept cut-outs.

    python3 tools/tonle_sap_sprites.py [<concepts> [<out>]]

reads the keyed game-size cut-outs in concepts/stages/tonle-sap/game-size/ and writes
apps/web/games/steel-and-dust-2/assets/sprites/lake/: the two piers, the boss raft, the drifting
log, the stake fence, the breakables, the collapsing planks, the gyrocopter and its bomb, and the
blast, water blast, fire, ring, warning ring, torch and spray strips. Each piece is cut from its sheet, scaled with hard edges,
tinted toward the stage's night (warm lamp and fire colours keep their own light), folded to a
small palette of its own, and the gyrocopter gets the 1 px near-black outline every fighter has.
Each strip is one row of frames of one size; src/data/lake-sprites.js holds the sizes.
"""
import math
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CONCEPTS = ROOT / 'concepts/stages/tonle-sap/game-size'
OUT = ROOT / 'apps/web/games/steel-and-dust-2/assets/sprites/lake'
OUTLINE = (4, 0, 0, 255)
# the stage's night: what the raiders and boats were tinted with
NIGHT_MUL = (0.74, 0.80, 0.96)
NIGHT_ADD = (2, 4, 12)
# the round 4 forest pier ends on a strangler fig sliced off by the edge of the painting: these
# boxes keep only the pier, and inside the seams only the brown wood and pale skulls, not the bark
FOREST_PIER = [(0, 28, 160, 96), (160, 28, 207, 96), (0, 96, 192, 104), (0, 104, 176, 118), (0, 118, 166, 154)]
FOREST_SEAMS = [(207, 28, 213, 72), (207, 72, 215, 96)]
# the raft's lanterns were painted with cold glass; they burn warm like every lamp on the lake
LANTERN = [(255, 214, 120), (246, 168, 72), (214, 118, 46)]
MARKET_HUT = {'room': 6, 'middle': 24, 'right': 44, 'post': 9}
# round 6's gyrocopter sheet: the whole machine in the first cell, scorched in the third, each
# GYRO_CELL wide from GYRO_TOP; its rotor is one tilted blade, its hub over the mast's top, and below
# the hub down to GYRO_BLADE_BOTTOM only what lies left of the mast is blade
GYRO_CELL, GYRO_TOP, GYRO_BLADE_BOTTOM = 75, 16, 21
GYRO_CELLS = {
    'gyro.png': {'left': 0, 'hub': (36, 13), 'mast': 29, 'mend': True},
    'gyro-hit.png': {'left': 152, 'hub': (33, 13), 'mast': 27, 'mend': False},
}
# fixes after the fold, found by the Fable review: the market pier's paper lanterns had grey cores,
# a pale dash of the fig's bark floated by the forest pier's skulls, and the planks' tops read as
# frost beside the road's grey boards
MARKET_LANTERN_CORES = ({(97, 82, 103): (255, 214, 140)}, (79, 30, 148, 50))
FOREST_DASH = ({(171, 192, 203): None, (105, 105, 111): None}, (210, 92, 216, 97))
PLANK_FROST = ({(173, 194, 240): (168, 160, 150), (137, 162, 216): (140, 134, 128), (134, 142, 174): (122, 116, 110)}, (0, 0, 198, 16))
# the planks' warm wood read as a table laid over the gap beside the boardwalk's grey boards: above
# this row it weathers to their grey, and the lip under it stays warm, the tell that they give way
PLANK_LIP = 21
# the forest pier's torch was painted burning, a still flame with a cold core: the game burns its
# own flame on it instead
FOREST_TORCH_FLAME = (148, 26, 164, 53)
RAFT_LANTERNS = [(8, 40, 44, 80), (348, 40, 384, 80)]
# the raft runs off the boss arena's left edge, and its left lantern stood on that edge, its glow
# cut in half: it is moved along the deck, whose top is row 78, into the arena
RAFT_LEFT_LANTERN = ((10, 36, 32, 78), 18)
# the key took a few pixels out of the market hut's dark window, and the water line left a crumb
# under a forest piling's foot; the gaps in the pier's bracing are water seen through, kept open
MARKET_WINDOW = (14, 34, 46, 54)
FOREST_CRUMB = (58, 147)


def is_warm(red, green, blue):
    # a lamp, a lantern or a flame: bright and far redder than blue; lit wood stays below this
    return max(red, green) >= 200 and red - blue >= 90 and red >= green


def night(colour, strength):
    channels = colour[:3]
    tinted = [channel * multiplier + lift for channel, multiplier, lift in zip(channels, NIGHT_MUL, NIGHT_ADD)]
    mixed = [round(channel + (target - channel) * strength) for channel, target in zip(channels, tinted)]

    return tuple(max(0, min(255, channel)) for channel in mixed)


def premultiplied(image):
    out = Image.new('RGBA', image.size)
    for x in range(image.width):
        for y in range(image.height):
            red, green, blue, alpha = image.getpixel((x, y))
            out.putpixel((x, y), (red * alpha // 255, green * alpha // 255, blue * alpha // 255, alpha))

    return out


def scaled(image, factor):
    if factor == 1:
        return image

    size = (max(1, round(image.width * factor)), max(1, round(image.height * factor)))
    smooth = Image.Resampling.LANCZOS if factor > 1 else Image.Resampling.BOX
    small = premultiplied(image).resize(size, smooth)

    out = Image.new('RGBA', size)
    for x in range(size[0]):
        for y in range(size[1]):
            red, green, blue, alpha = small.getpixel((x, y))
            if alpha >= 128:
                out.putpixel((x, y), tuple(min(255, channel * 255 // alpha) for channel in (red, green, blue)) + (255,))

    return out


def solid(image):
    # pixel art has no half-painted pixels: the key's soft edge would turn into a halo once tinted
    out = Image.new('RGBA', image.size)
    for x in range(image.width):
        for y in range(image.height):
            red, green, blue, alpha = image.getpixel((x, y))
            if alpha >= 128:
                out.putpixel((x, y), (red, green, blue, 255))

    return out


def flattened(image, spots, count, strength):
    row = Image.new('RGB', (len(spots), 1))
    for i, spot in enumerate(spots):
        row.putpixel((i, 0), night(image.getpixel(spot), strength))

    return row.quantize(colors=count, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')


def fold(image, colours, warm_colours, strength):
    # the warm accents and the rest are folded apart, so a lamp never greys into the wood round it
    cold, warm = [], []
    for x in range(image.width):
        for y in range(image.height):
            pixel = image.getpixel((x, y))
            if pixel[3]:
                (warm if is_warm(*pixel[:3]) else cold).append((x, y))

    out = Image.new('RGBA', image.size)
    for spots, count, tint in ((cold, colours, strength), (warm, warm_colours, 0)):
        if spots:
            flat = flattened(image, spots, count, tint)
            for i, spot in enumerate(spots):
                out.putpixel(spot, flat.getpixel((i, 0)) + (255,))

    return out


def touches_paint(image, x, y):
    for near_x, near_y in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        inside = 0 <= near_x < image.width and 0 <= near_y < image.height
        if inside and image.getpixel((near_x, near_y))[3] == 255 and image.getpixel((near_x, near_y)) != OUTLINE:
            return True

    return False


def outlined(image):
    out = Image.new('RGBA', (image.width + 2, image.height + 2))
    out.alpha_composite(image, (1, 1))

    for x in range(out.width):
        for y in range(out.height):
            if not out.getpixel((x, y))[3] and touches_paint(out, x, y):
                out.putpixel((x, y), OUTLINE)

    return out


def shifted(image, box, columns):
    out = image.copy()
    piece = image.crop(box)
    out.paste((0, 0, 0, 0), box)
    out.alpha_composite(piece, (box[0] + columns, box[1]))

    return out


def warm_lanterns(image, boxes):
    for x0, y0, x1, y1 in boxes:
        for x in range(x0, x1):
            for y in range(y0, y1):
                red, green, blue, alpha = image.getpixel((x, y))
                if alpha and blue > red and (red + green + blue) / 3 > 150:
                    level = 0 if red > 215 else 1 if red > 170 else 2
                    image.putpixel((x, y), LANTERN[level] + (255,))

    return image


def neighbours(image, x, y):
    for near_x in (x - 1, x, x + 1):
        for near_y in (y - 1, y, y + 1):
            if 0 <= near_x < image.width and 0 <= near_y < image.height and image.getpixel((near_x, near_y))[3]:
                yield near_x, near_y


def part_from(image, start, seen):
    stack, part = [start], []
    seen.add(start)
    while stack:
        spot = stack.pop()
        part.append(spot)
        for near in neighbours(image, *spot):
            if near not in seen:
                seen.add(near)
                stack.append(near)

    return part


def connected_parts(image):
    seen = set()
    parts = []
    for x in range(image.width):
        for y in range(image.height):
            if (x, y) not in seen and image.getpixel((x, y))[3]:
                parts.append(part_from(image, (x, y), seen))

    return parts


def settled(image):
    # loose shards fall to the bottom row, each where it lay sideways, as a pile on the ground
    out = Image.new('RGBA', image.size)
    for part in connected_parts(image):
        drop = image.height - 1 - max(y for _, y in part)
        for x, y in part:
            out.putpixel((x, y + drop), image.getpixel((x, y)))

    return out


def without_specks(image, smallest=4):
    out = image.copy()
    for part in connected_parts(image):
        if len(part) < smallest:
            for spot in part:
                out.putpixel(spot, (0, 0, 0, 0))

    return out


def without_part_at(image, point):
    out = image.copy()
    for spot in next((part for part in connected_parts(image) if point in part), []):
        out.putpixel(spot, (0, 0, 0, 0))

    return out


def clear_regions(image):
    seen, regions = set(), []
    for start in ((x, y) for x in range(image.width) for y in range(image.height)):
        if start in seen or image.getpixel(start)[3]:
            continue

        seen.add(start)
        region, open_spots = [], [start]
        while open_spots:
            spot = open_spots.pop()
            region.append(spot)
            for near in side_by_side(image, spot):
                if near not in seen and not image.getpixel(near)[3]:
                    seen.add(near)
                    open_spots.append(near)

        regions.append(region)

    return regions


def side_by_side(image, spot):
    x, y = spot
    near = ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))

    return [(near_x, near_y) for near_x, near_y in near if 0 <= near_x < image.width and 0 <= near_y < image.height]


def without_holes(image, box):
    # clear pixels walled in by the window's paint are a slip of the key
    out = image.copy()
    left_x, top, right_x, bottom = box
    inside = lambda region: all(left_x <= x < right_x and top <= y < bottom for x, y in region)
    for hole in filter(inside, clear_regions(image)):
        unfilled = set(hole)
        while unfilled:
            for spot in [spot for spot in unfilled if any(near not in unfilled for near in side_by_side(out, spot))]:
                painted = [out.getpixel(near) for near in side_by_side(out, spot) if near not in unfilled]
                out.putpixel(spot, max(set(painted), key=painted.count))
                unfilled.discard(spot)

    return out


def without_tree(image, keep, seams):
    out = Image.new('RGBA', image.size)
    for x0, y0, x1, y1 in keep:
        out.alpha_composite(image.crop((x0, y0, x1, y1)), (x0, y0))

    for x0, y0, x1, y1 in seams:
        for x in range(x0, x1):
            for y in range(y0, y1):
                red, green, blue, alpha = image.getpixel((x, y))
                if alpha and (red >= blue or red + green + blue > 450):
                    out.putpixel((x, y), (red, green, blue, alpha))

    return without_specks(out)


def with_whole_hut(image, room, middle, right, post):
    # the market pier's painting sliced its shop hut and its beams down the left edge: the hut is
    # completed from its own right half, mirrored round its middle, and the beams end at the first
    # post, all moved `room` columns right to make space
    out = Image.new('RGBA', (image.width + room, image.height))
    out.alpha_composite(image, (room, 0))

    left = 2 * middle - right
    for y in range(15, 85):
        for x in range(room + left):
            out.putpixel((x, y), (0, 0, 0, 0))

        for x in range(middle, right):
            out.putpixel((room + 2 * middle - x - 1, y), image.getpixel((x, y)))

    for y in range(85, image.height):
        for x in range(room + post):
            out.putpixel((x, y), (0, 0, 0, 0))

    return out


def is_blade(spec, x, y):
    return y < spec['hub'][1] or (y <= GYRO_BLADE_BOTTOM and x < spec['mast'])


def whole_blade(cell, spec):
    # the painting's edge cut the first cell's blade off at one tip: there the blade is its whole
    # half turned round the hub
    hub_x, hub_y = spec['hub']
    blade = Image.new('RGBA', cell.size)
    for x in range(cell.width):
        for y in range(cell.height):
            pixel = cell.getpixel((x, y))
            if not (pixel[3] and is_blade(spec, x, y)) or (spec['mend'] and x < hub_x):
                continue

            blade.putpixel((x, y), pixel)
            turned = (2 * hub_x - x, 2 * hub_y - y)
            if spec['mend'] and turned[0] >= 0 and 0 <= turned[1] < cell.height:
                blade.putpixel(turned, pixel)

    return blade


def blade_axis(blade, hub):
    hub_x, hub_y = hub
    spots = [(x - hub_x, y - hub_y) for x in range(hub_x, blade.width) for y in range(blade.height)
             if blade.getpixel((x, y))[3]]
    along_x, along_y = sum(x for x, _ in spots), sum(y for _, y in spots)
    length = math.hypot(along_x, along_y) or 1

    return along_x / length, along_y / length


def rotor_spun(cell, spec, squash):
    # a rotor seen side-on spins by growing short and long: the tilted blade shortens along its own
    # length toward the hub, as thick as ever, the body left as it is
    body = Image.new('RGBA', cell.size)
    for x in range(cell.width):
        for y in range(cell.height):
            pixel = cell.getpixel((x, y))
            if pixel[3] and not is_blade(spec, x, y):
                body.putpixel((x, y), pixel)

    hub_x, hub_y = spec['hub']
    blade = whole_blade(cell, spec)
    axis_x, axis_y = blade_axis(blade, spec['hub'])
    spun = Image.new('RGBA', cell.size)
    for x in range(blade.width):
        for y in range(blade.height):
            pixel = blade.getpixel((x, y))
            if pixel[3]:
                along = (x - hub_x) * axis_x + (y - hub_y) * axis_y
                to_x = round(x - along * (1 - squash) * axis_x)
                to_y = round(y - along * (1 - squash) * axis_y)
                spun.putpixel((to_x, to_y), pixel)

    body.alpha_composite(spun)

    return body


def gyro_frames(sheet, spec):
    # the painting faces left, and the game's sprites face right
    left = spec['left']
    cell = sheet.crop((left, GYRO_TOP, left + GYRO_CELL, GYRO_TOP + 70))
    frames = [rotor_spun(cell, spec, squash) for squash in (1, 0.55, 0.2)]

    return [outlined(frame.transpose(Image.Transpose.FLIP_LEFT_RIGHT)) for frame in frames]


def lit_bomb(image):
    # a bomb painted near black is lost against the night: iron grey, a cold rim light on its
    # upper left and its fuse burning at the tip
    body = [(x, y) for x in range(image.width) for y in range(image.height)
            if image.getpixel((x, y))[3] and image.getpixel((x, y)) != OUTLINE]
    left = min(x for x, _ in body)
    top, bottom = min(y for _, y in body), max(y for _, y in body)

    for x, y in body:
        rim = y > top + 3 and (x - left) + (y - (top + bottom) // 2) <= 3
        image.putpixel((x, y), (150, 170, 214, 255) if rim else (58, 66, 92, 255))

    tip = min(body, key=lambda spot: (spot[1], -spot[0]))
    image.putpixel(tip, (255, 214, 110, 255))

    return image


def piece(sheet, box, factor=1):
    return scaled(solid(sheet.crop(box)), factor)


def trimmed(image):
    box = image.getbbox()

    return image.crop(box) if box else image


def side_trimmed(image):
    box = image.getbbox()

    return image.crop((box[0], 0, box[2], image.height)) if box else image


def strip(frames, width, height, place='bottom'):
    out = Image.new('RGBA', (width * len(frames), height))
    for i, frame in enumerate(frames):
        x = i * width + (width - frame.width) // 2
        y = height - frame.height if place == 'bottom' else (height - frame.height) // 2
        out.alpha_composite(frame, (x, max(0, y)))

    return out


def recoloured(image, swaps, box=None):
    out = image.copy()
    x0, y0, x1, y1 = box or (0, 0, image.width, image.height)
    for x in range(x0, x1):
        for y in range(y0, y1):
            pixel = image.getpixel((x, y))
            if pixel[3] and pixel[:3] in swaps:
                swap = swaps[pixel[:3]]
                out.putpixel((x, y), swap + (255,) if swap else (0, 0, 0, 0))

    return out


def save(image, name, colours, warm=6, strength=0.5, after=None):
    out = fold(image, colours, warm, strength)
    out = after(out) if after else out
    out.save(name if isinstance(name, Path) else OUT / name)
    print(name, out.size, len(out.getcolors(1 << 16) or []), 'colours')

    return out


def build_landings(sheet):
    market = with_whole_hut(solid(sheet('r4/r4-pier-market.png')), **MARKET_HUT)
    save(market, 'pier-market.png', 28, 6, 0.45,
         lambda out: without_holes(recoloured(out, *MARKET_LANTERN_CORES), MARKET_WINDOW))

    forest = without_tree(solid(sheet('r4/r4-pier-forest.png')), FOREST_PIER, FOREST_SEAMS)
    save(forest, 'pier-forest.png', 28, 6, 0.45,
         lambda out: without_part_at(unlit(recoloured(out, *FOREST_DASH)), FOREST_CRUMB))

    raft = warm_lanterns(solid(sheet('r4/r4-pool-raft.png')), RAFT_LANTERNS)
    save(scaled(raft, 0.9), 'pool-raft.png', 24, 6, 0.4, lambda out: shifted(out, *RAFT_LEFT_LANTERN))


def build_breakables(sheet):
    jars, goods = sheet('pod-shards.png'), sheet('breakables.png')
    frames = [
        piece(jars, (5, 1, 25, 29)),
        piece(jars, (32, 38, 53, 60)),
        piece(jars, (59, 3, 94, 29)),
        piece(jars, (59, 39, 106, 60)),
        piece(goods, (53, 4, 86, 28)),
        settled(piece(goods, (53, 32, 87, 60))),
        piece(goods, (89, 6, 107, 28)),
        settled(piece(goods, (87, 32, 108, 60))),
    ]
    save(strip([trimmed(frame) for frame in frames], 48, 30), 'breakables.png', 24, 6, 0.5)


def build_obstacles(sheet):
    save(trimmed(piece(sheet('obstacles2.png'), (17, 8, 159, 45), 90 / 142)), 'log.png', 16, 4, 0.5)

    fence = sheet('fence-break.png')
    frames = [trimmed(piece(fence, box)) for box in ((6, 16, 43, 57), (49, 16, 86, 56), (93, 38, 125, 57))]
    save(strip(frames, 40, 42), 'fence.png', 16, 4, 0.5)

    build_breakables(sheet)

    planks = sheet('planks-break.png')
    frames = [piece(planks, (x, 30, x + 66, 117)) for x in (9, 85, 161)]
    save(strip(frames, 66, 87), 'planks.png', 20, 4, 0.5, lambda out: weathered(recoloured(out, *PLANK_FROST), PLANK_LIP))


def build_raid(sheet):
    gyros = sheet('r6/r6-gyro-hurt.png')
    for name, spec in GYRO_CELLS.items():
        # a pixel clear of each side, past the outline, so no rotor tip touches the frame's edge
        save(strip(gyro_frames(gyros, spec), GYRO_CELL + 4, 72), name, 24, 6, 0.5)

    bomb = outlined(trimmed(piece(sheet('fx-storm.png'), (154, 66, 190, 106), 0.42)))
    save(lit_bomb(bomb), 'bomb.png', 8, 2, 0)

    blast = sheet('fx-blast.png')
    # the painting's last frame, a dark puff round an ember, reads as a bomb left lying on the deck
    boxes = ((22, 50, 39, 68), (51, 38, 83, 71), (87, 26, 141, 77), (143, 33, 183, 73))
    frames = [trimmed(piece(blast, box)) for box in boxes]
    # round 5's smoke, its cloud then its wisps, thins the blast out instead of it popping away
    smoke = sheet('r5/r5-blast-smoke.png')
    frames += [trimmed(piece(smoke, box, 0.33)) for box in ((4, 8, 156, 117), (156, 20, 273, 103))]
    save(strip(frames, 56, 52, 'middle'), 'blast.png', 16, 10, 0, without_specks)

    fire = sheet('fx-fire.png')
    frames = [trimmed(piece(fire, (x, 16, x + 30, 48))) for x in (7, 44, 82, 119)]
    save(strip(frames, 30, 32), 'fire.png', 8, 10, 0)


def lit_box(image, threshold=60):
    lit = [(x, y) for x in range(image.width) for y in range(image.height) if sum(image.getpixel((x, y))[:3]) > threshold]

    return min(x for x, _ in lit), min(y for _, y in lit), max(x for x, _ in lit) + 1, max(y for _, y in lit) + 1


def flames_on_black(image, box):
    # the torch flames came inside painted frames: only the flame's own fire is kept
    out = Image.new('RGBA', image.size)
    x0, y0, x1, y1 = box
    for x in range(x0, x1):
        for y in range(y0, y1):
            red, green, blue = image.getpixel((x, y))[:3]
            # the flame's white-hot heart is as much its fire as the orange round it
            if red > 150 and green > 40 and (red > blue + 60 or blue > 170):
                out.putpixel((x, y), (red, green, blue, 255))

    return trimmed(out)


def build_round5_effects(sheet):
    water = sheet('r5/r5-water-blast.png')
    # every frame keeps the same rows, so the rings spreading lower than the spout's foot stay on
    # the water they were painted on, not lifted to one bottom row and cut there
    columns = ((0, 47), (47, 95), (95, 144), (144, 191), (191, 240), (240, 288))
    frames = [side_trimmed(piece(water, (left, 21, right, 89))) for left, right in columns]
    save(strip(frames, 48, 68), 'water-blast.png', 12, 2, 0.2)

    rings = Image.open(CONCEPTS / 'r5' / 'r5-bomb-mark-glow.png').convert('RGB')
    glows = [rings.crop(box).crop(lit_box(rings.crop(box))) for box in ((4, 0, 112, 103), (112, 0, 190, 103), (190, 0, 238, 103))]
    # one factor for all three, so the ring still closes in from frame to frame
    factor = 32 / glows[0].width
    frames = [glow.resize((round(glow.width * factor), round(glow.height * factor)), Image.Resampling.LANCZOS) for glow in glows]
    ring_strip = Image.new('RGB', (34 * 3, 34))
    for i, frame in enumerate(frames):
        ring_strip.paste(frame, (i * 34 + (34 - frame.width) // 2, (34 - frame.height) // 2))
    ring_strip.convert('RGBA').save(OUT / 'bomb-ring.png')
    print('bomb-ring.png', ring_strip.size, 'light on black')

    torches = Image.open(CONCEPTS / 'r5' / 'r5-torch-flame-loose.png').convert('RGBA')
    # inside each painted frame's wooden border, which is as warm as the flame
    frames = [flames_on_black(torches, (x + 8, 52, x + 78, 124)) for x in (7, 105, 205, 305)]
    # as tall as the painted flame it replaces on the forest pier's torch
    frames = [frame.resize((13, round(13 * frame.height / frame.width)), Image.Resampling.BOX) for frame in frames]
    save(strip([solid(frame) for frame in frames], 16, 22), 'torch.png', 8, 6, 0)


def thinned_out(image, columns=20):
    # the wake's far end was cut straight by the painting: it thins out over its last columns, a
    # pixel kept or not by a fixed pattern, so its edges stay hard
    out = image.copy()
    for x in range(min(columns, image.width)):
        for y in range(image.height):
            if (x * 7 + y * 13) % columns >= x:
                out.putpixel((x, y), (0, 0, 0, 0))

    return out


def build_water(sheet):
    splash = sheet('splash-fx.png')
    boxes = ((11, 10, 33, 21), (39, 10, 72, 23), (77, 6, 133, 25))
    save(strip([trimmed(piece(splash, box)) for box in boxes], 58, 20, 'middle'), 'rings.png', 10, 2, 0.3)

    save(trimmed(piece(splash, (74, 29, 136, 55))), 'spray.png', 10, 2, 0.3)
    save(trimmed(piece(splash, (9, 57, 134, 78))), 'wake.png', 10, 2, 0.3, thinned_out)


def without_edge_crumbs(image, largest=2):
    # the neighbouring bird's beak or toe, a pixel or two over the fixed column, would flicker at
    # the frame's edge as the bird flaps
    out = image.copy()
    for part in connected_parts(image):
        xs = [x for x, _ in part]
        if len(part) <= largest and (min(xs) == 0 or max(xs) == image.width - 1):
            for spot in part:
                out.putpixel(spot, (0, 0, 0, 0))

    return out


def unlit(image):
    out = image.copy()
    out.paste((0, 0, 0, 0), FOREST_TORCH_FLAME)

    return out


def weathered(image, lip):
    out = image.copy()
    for x in range(image.width):
        for y in range(lip):
            red, green, blue, alpha = image.getpixel((x, y))
            if alpha and red > blue + 30:
                grey = 0.3 * red + 0.59 * green + 0.11 * blue
                out.putpixel((x, y), (round(grey * 1.04), round(grey * 0.99), round(grey * 0.95), alpha))

    return out


def build_life(sheet):
    # the round 4 life sheets: an egret flapping (its frames touch beak to tail, so they are cut
    # at fixed columns) and a fish leaping from a ring of water and diving back
    egret = sheet('r4/r4-life-egret.png')
    frames = [without_edge_crumbs(piece(egret, (x, 5, x + 23, 27))) for x in (1, 24, 47, 70)]
    save(strip(frames, 23, 22), 'egret.png', 12, 2, 0.35)

    fish = sheet('r4/r4-life-fish.png')
    frames = [piece(fish, (x, 10, x + 26, 37)) for x in (2, 28, 55, 81)]
    save(strip(frames, 26, 27), 'fish.png', 12, 2, 0.35)


def build(concepts):
    def sheet(name):
        return Image.open(concepts / name).convert('RGBA')

    build_landings(sheet)
    build_obstacles(sheet)
    build_raid(sheet)
    # imported here: the wreck's module builds on this one's own steps
    from speedboat_wreck import build_wreck
    build_wreck(OUT)
    build_round5_effects(sheet)
    build_water(sheet)
    build_life(sheet)


if __name__ == '__main__':
    concepts = Path(sys.argv[1]) if len(sys.argv) > 1 else CONCEPTS
    OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else OUT
    OUT.mkdir(parents=True, exist_ok=True)
    build(concepts)
