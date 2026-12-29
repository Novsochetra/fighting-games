"""What breaks the great wall under the Naga Stair's landings: a buttress, a string course, a niche with a
lamp, the mouth of a drain, and the strangler's roots coming down over the stones."""
from pb_zone_stair_backs import niche, piece
from pb_zone_stair_tools import blank, keep, labelled, lay, mossed, np, olive, ordered, picture_of, pixels_of, trim


def gate(left, top, right, bottom):
    return pixels_of(ordered('laterite-gate'))[top:bottom, left:right]


def buttress(height=92):
    """One of the gallery's pillars, standing before the wall with its feet in the water."""
    pillar = gate(103, 92, 144, 196)
    head, shaft, foot = pillar[:27], pillar[29:90], pillar[90:]
    body = np.concatenate([shaft] * 2)[:height - len(head) - len(foot)]
    side = np.concatenate([head, body, foot])
    side[:, -1] = side[:, -1] // 2

    return mossed(olive(picture_of(side)), 31, 0.3, 4)


def spout():
    """The drain's mouth: a sandstone block with a lip, and the dark wet streak it has left."""
    canvas = blank(24, 58)
    frame = pixels_of(niche(20, 18))
    lay(canvas, picture_of(frame), 2, 0)
    pixels = pixels_of(canvas)
    pixels[14:18, 6:18] = (196, 172, 128, 255)
    pixels[18:20, 6:18] = (98, 82, 66, 255)
    chance = np.random.default_rng(3)
    for x in range(5, 20):
        long = 20 + int(16 * np.sin((x - 5) / 14 * np.pi)) + chance.integers(-4, 5)
        for y in range(20, min(58, 20 + long)):
            pixels[y, x] = (84, 88, 48, 255) if (x * 7 + y // 3 * 5) % 11 < 3 else (56, 52, 42, 255)

    return picture_of(pixels)


def lamp_niche():
    canvas = niche(24, 30)
    pixels = pixels_of(canvas)
    down, across = np.mgrid[0:21, 0:16]
    light = 1 - np.hypot(across - 7.5, (down - 9) * 0.8) / 11
    glow = np.array(((30, 24, 26), (58, 34, 28), (104, 54, 30), (162, 88, 38), (214, 136, 58)))
    pixels[4:25, 4:20, :3] = glow[np.clip(light * 5, 0, 4).astype(int)]
    canvas = picture_of(pixels)
    lay(canvas, piece('bracket-lamp-0'), 6, 11)

    return mossed(canvas, 3, 0.2, 3)


def roots():
    """The strangler's roots alone, lifted from the gallery by their pale wood."""
    pixels = gate(20, 88, 106, 206)
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    wood = (pixels[..., 3] > 0) & (green * 100 > red * 66) & (red > blue + 12) & (green < red * 0.95)
    pixels[:4] = 0
    pixels[~wood] = 0
    groups, count = labelled(pixels[..., 3] > 0)
    largest = max(range(1, count + 1), key=lambda group: (groups == group).sum())
    pixels[groups != largest] = 0
    kept = [y for y in range(pixels.shape[0]) if y % 5 != 4]

    return trim(picture_of(pixels[kept]))


if __name__ == '__main__':
    keep('st-buttress', buttress(), 20)
    keep('st-spout', spout(), 12)
    keep('st-lamp-niche', lamp_niche(), 16)
    keep('st-wall-roots', roots(), 14)
