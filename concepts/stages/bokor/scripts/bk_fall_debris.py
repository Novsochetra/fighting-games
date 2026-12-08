"""The fall's debris and round 1's fall shaft and ride fog band, drawn pixel by pixel and written to
art/ (bk_rides.py reads fall-debris.png and fall-shaft.png from there):

- fall-shaft.png: the brick shaft the heroes fall down into the cellars, darker toward the cellar
  and its sides, with broken joists and hanging boards, plaster laths, a broken iron riser down the
  right side, torn at its foot and dripping, and the cellar vault's crown broken open across the
  foot (bk_r3_fall_shaft.py draws round 3's, with more to pass on the way down),
- fall-debris.png: floor boards, plaster chunks, paving tiles and bricks falling, some trailing
  dust, and dust motes,
- ride-fog-band.png: a fog band of painted lobes, no rows (round 2's bk_r2_fog.py draws the band
  kept in art/r2/).

It also writes v-fall-shaft.png, v-fall-debris.png and v-fogband.png, copies to view, to the
folder it is run from.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bk_fall_debris.py
"""
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ART = Path(__file__).resolve().parents[1] / 'art'
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32
WIDTH, HEIGHT = 384, 684
BRICKS = [(72, 52, 54), (60, 46, 50), (80, 58, 56), (66, 50, 52)]
TIMBER = [(46, 38, 34), (74, 58, 48), (107, 84, 66), (141, 116, 88)]
IRON = [(28, 44, 48), (43, 65, 70), (63, 91, 95), (95, 127, 127)]
STONE = [(59, 75, 82), (86, 104, 110), (116, 135, 138), (151, 168, 168)]
RUST = (148, 72, 44)
PLASTER = (205, 214, 196)
DEBRIS_WIDTH, DEBRIS_HEIGHT = 384, 300
FOG_WIDTH, FOG_HEIGHT = 768, 120
# broken boards hanging from the joists: where each hangs from, its length and its angle
BOARDS = ((60, 56, 44, 1.25), (96, 56, 30, 1.05), (126, 56, 52, 1.45), (300, 94, 40, 1.9), (270, 94, 26, 2.2))
FOG_LIGHT, FOG_MID, FOG_LOW = (242, 246, 244), (219, 229, 230), (184, 200, 204)


def lay_course(wall, course, rng):
    height, width = wall.shape[:2]
    mortar = (28, 34, 40)
    offset = 0 if course % 2 == 0 else 4
    for brick in range(-1, width // 8 + 2):
        colour = BRICKS[rng.randrange(4)] if rng.random() > 0.14 else (56, 74, 78)
        for row in range(3):
            y = course * 4 + row
            if y >= height:
                continue

            lit = tuple(min(255, int(value * (1.1 if row == 0 else 1))) for value in colour)
            for column in range(7):
                x = brick * 8 + offset + column
                if 0 <= x < width:
                    wall[y, x] = lit

    if course * 4 + 3 < height:
        wall[course * 4 + 3, :] = mortar

    for brick in range(-1, width // 8 + 2):
        x = brick * 8 + offset + 7
        for row in range(3):
            if course * 4 + row < height and 0 <= x < width:
                wall[course * 4 + row, x] = mortar


def shaded_wall():
    rng = random.Random(3)
    wall = np.zeros((HEIGHT, WIDTH, 3), 'uint8')
    for course in range(0, HEIGHT // 4 + 2):
        lay_course(wall, course, rng)

    # darker toward the cellar, and toward the shaft's sides
    shaded = wall.astype(float)
    shaded *= 0.92 - 0.25 * (np.arange(HEIGHT)[:, None, None] / HEIGHT)
    shaded *= 1 - 0.18 * np.abs(np.arange(WIDTH)[None, :, None] - 192) / 192

    return Image.fromarray(shaded.clip(0, 255).astype('uint8'))


def draw_joist(pixels, left, right, top, ragged_right=True, seed=0, height=9):
    rng = random.Random(seed)
    for row in range(height):
        jag = rng.randint(0, 6)
        start, end = (left, right - jag) if ragged_right else (left + jag, right)
        for x in range(start, end):
            shade = TIMBER[2] if row == 0 else (TIMBER[0] if row == height - 1 else TIMBER[1])
            if row in (3, 6) and (x * 7 + row) % 11 < 7:
                shade = TIMBER[0]

            pixels[x, top + row] = shade

    # its shadow on the wall under it
    for x in range(left, right):
        for step in range(3):
            if top + height + step < HEIGHT:
                pixels[x, top + height + step] = tuple(int(value * 0.6) for value in pixels[x, top + height + step])


def draw_board(pixels, x, y, length, angle, width=3):
    along_x, along_y = math.cos(angle), math.sin(angle)
    for step in range(length):
        for k in range(width):
            board_x = int(x + along_x * step - along_y * k)
            board_y = int(y + along_y * step + along_x * k)
            if 0 <= board_x < WIDTH and 0 <= board_y < HEIGHT:
                pixels[board_x, board_y] = TIMBER[2] if k == 0 else (TIMBER[1] if k < width - 1 else TIMBER[0])


def draw_riser(pixels):
    for y in range(120, 470):
        for k, shade in enumerate([IRON[1], IRON[3], IRON[2], IRON[1], IRON[0], IRON[0]]):
            pixels[322 + k, y] = shade

        if (y * 13) % 97 < 6:
            pixels[324, y] = RUST

    for top in (150, 260, 370):
        for y in range(top, top + 7):
            for x in range(316, 334):
                pixels[x, y] = IRON[2] if y == top else (IRON[0] if y == top + 6 else IRON[1])

        pixels[318, top + 3] = IRON[3]
        pixels[331, top + 3] = IRON[3]

    # its torn end, and a drip under it
    for k in range(6):
        for x in range(322 + k // 2, 328 - k // 3):
            pixels[x, 470 + k] = IRON[0] if k > 3 else IRON[1]

    for y in range(482, 560, 9):
        pixels[325, y] = (150, 190, 190)


def vault_crown(x):
    return 612 + 68 * ((x - 192) / 192) ** 2


def draw_vault(pixels):
    # the vault's crown across the foot, broken open in the middle
    for x in range(WIDTH):
        crown = int(vault_crown(x))
        gap = abs(x - 192) < 58 + 6 * math.sin(x * 0.7)
        for y in range(crown, HEIGHT):
            if gap:
                pixels[x, y] = (10, 20, 24) if y > crown + 6 else (16, 28, 34)
            elif y < crown + 16:
                depth = y - crown
                shade = STONE[2] if depth < 2 else (STONE[1] if depth < 12 else STONE[0])
                if (x + int((x - 192) * 0.04 * depth)) % 14 == 0:
                    shade = STONE[0]

                pixels[x, y] = shade
            else:
                pixels[x, y] = (14, 26, 31)

    # broken stones at the gap's lips
    for start, step in ((132, 1), (250, -1)):
        for k in range(10):
            for j in range(8 - k // 2):
                x = start + step * k
                y = int(vault_crown(x)) + j + k // 3
                if 0 <= x < WIDTH and y < HEIGHT:
                    pixels[x, y] = STONE[1] if j < 2 else STONE[0]


def fall_shaft():
    image = shaded_wall()
    pixels = image.load()
    draw_joist(pixels, 0, 150, 46, seed=1)
    draw_joist(pixels, 250, 384, 84, ragged_right=False, seed=2)
    for x, y, length, angle in BOARDS:
        draw_board(pixels, x, y, length, angle)

    # plaster laths still nailed to the first joist
    for x in range(8, 60, 6):
        for y in range(55, 61):
            pixels[x, y] = (170, 180, 165)
            pixels[x + 1, y] = (140, 152, 140)

    draw_riser(pixels)
    draw_vault(pixels)

    return image.quantize(48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')


def draw_block(pixels, centre, size, angle, fill, edge):
    centre_x, centre_y = centre
    width, height = size
    cosine, sine = math.cos(angle), math.sin(angle)
    for down in range(-height - 2, height + 3):
        for across in range(-width - 2, width + 3):
            u = across * cosine + down * sine
            v = -across * sine + down * cosine
            x, y = int(centre_x + across), int(centre_y + down)
            if abs(u) <= width / 2 and abs(v) <= height / 2 and 0 <= x < DEBRIS_WIDTH and 0 <= y < DEBRIS_HEIGHT:
                on_edge = abs(u) > width / 2 - 1 or abs(v) > height / 2 - 1
                pixels[x, y] = (edge if on_edge else (fill(u, v) if callable(fill) else fill)) + (255,)


def draw_dust_trail(pixels, centre_x, centre_y, length):
    for k in range(length):
        left = 1 - k / length
        for shift in (-2, -1, 0, 1, 2):
            x, y = int(centre_x + shift), int(centre_y - 8 - k)
            inside = 0 <= x < DEBRIS_WIDTH and 0 <= y < DEBRIS_HEIGHT
            if inside and BAYER[y % 4, x % 4] < left * 0.7 and pixels[x, y][3] == 0:
                pixels[x, y] = PLASTER + (150,)


def board_face(_, v):
    return TIMBER[2] if v < 0 else TIMBER[1]


def plaster_face(_, v):
    return PLASTER if v < 0 else (174, 187, 170)


def tile_face(u, v):
    return (47, 76, 85) if (u < 0) == (v < 0) else PLASTER


def draw_falling_piece(pixels, kind, spot, rng):
    angle = rng.uniform(0, math.pi)
    if kind == 0:
        draw_block(pixels, spot, (rng.randint(22, 38), 5), angle, board_face, TIMBER[0])
        draw_dust_trail(pixels, *spot, rng.randint(24, 46))
    elif kind == 1:
        size = (rng.randint(9, 16), rng.randint(7, 11))
        draw_block(pixels, spot, size, angle, plaster_face, (143, 160, 148))
        if rng.random() < 0.6:
            draw_dust_trail(pixels, *spot, rng.randint(18, 34))
    elif kind == 2:
        # a Terrace paving tile, half teal and half cream
        draw_block(pixels, spot, (12, 12), angle, tile_face, (32, 55, 63))
    else:
        draw_block(pixels, spot, (10, 6), angle, (110, 66, 56), (60, 40, 42))


def fall_debris():
    rng = random.Random(9)
    image = Image.new('RGBA', (DEBRIS_WIDTH, DEBRIS_HEIGHT), (0, 0, 0, 0))
    pixels = image.load()
    spots = [(rng.randint(20, 364), rng.randint(30, 280)) for _ in range(26)]
    for i, spot in enumerate(spots):
        draw_falling_piece(pixels, i % 4, spot, rng)

    for _ in range(60):
        x, y = rng.randint(0, DEBRIS_WIDTH - 1), rng.randint(0, DEBRIS_HEIGHT - 1)
        if pixels[x, y][3] == 0:
            pixels[x, y] = PLASTER + (170,)

    return image


def add_lobe(fog, centre, radius, colour, shade):
    covered, colours = fog
    centre_x, centre_y = centre
    down = np.arange(FOG_HEIGHT)[:, None]
    across = np.arange(FOG_WIDTH)[None, :]
    for shift in (-FOG_WIDTH, 0, FOG_WIDTH):
        inside = np.hypot(across - (centre_x + shift), down - centre_y) <= radius
        covered[inside] = True
        colours[inside] = colour
        # a crescent of shade on the lobe's lower right
        off_centre = np.hypot(across - (centre_x + shift) + radius * 0.35, down - centre_y + radius * 0.35)
        crescent = inside & (off_centre > radius * 0.95)
        colours[crescent] = shade


def lobed_fog_band():
    rng = random.Random(4)
    covered = np.zeros((FOG_HEIGHT, FOG_WIDTH), bool)
    colours = np.zeros((FOG_HEIGHT, FOG_WIDTH, 3), 'uint8')
    covered[40:82] = True
    colours[40:82] = FOG_MID

    # the under side first, then the tops over it
    fog = (covered, colours)
    for i in range(34):
        centre = ((i * FOG_WIDTH / 34 + rng.uniform(-9, 9)) % FOG_WIDTH, rng.uniform(78, 92))
        add_lobe(fog, centre, rng.uniform(11, 20), FOG_LOW, (160, 178, 184))

    for i in range(30):
        centre = ((i * FOG_WIDTH / 30 + rng.uniform(-10, 10)) % FOG_WIDTH, rng.uniform(30, 48))
        add_lobe(fog, centre, rng.uniform(13, 24), FOG_LIGHT, FOG_MID)

    for _ in range(16):
        centre = (rng.uniform(0, FOG_WIDTH), rng.uniform(52, 70))
        add_lobe(fog, centre, rng.uniform(10, 18), FOG_LIGHT, FOG_MID)

    alpha = np.where(covered, 235, 0).astype('uint8')
    ring = covered & ~ndimage.binary_erosion(covered, iterations=3)
    threshold = BAYER[np.arange(FOG_HEIGHT)[:, None] % 4, np.arange(FOG_WIDTH)[None, :] % 4]
    alpha[ring & (threshold > 0.55)] = 0

    return Image.fromarray(np.dstack([colours, alpha]), 'RGBA')


def on_ground(image, colour):
    ground = Image.new('RGBA', image.size, colour + (255,))
    ground.alpha_composite(image)

    return ground.convert('RGB')


def main():
    shaft = fall_shaft()
    shaft.save(ART / 'fall-shaft.png')
    shaft.save('v-fall-shaft.png')

    debris = fall_debris()
    debris.save(ART / 'fall-debris.png')
    on_ground(debris, (40, 44, 50)).save('v-fall-debris.png')

    band = lobed_fog_band()
    band.save(ART / 'ride-fog-band.png')
    on_ground(band, (60, 80, 90)).save('v-fogband.png')


if __name__ == '__main__':
    main()
