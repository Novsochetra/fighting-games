"""The Naga Stair's trees, stones and camp, cut whole from the ordered pictures."""
from pb_fit import folded, shrunk
from pb_zone_stair_tools import LATERITE, cut, keep, mossed, np, olive, picture_of, pixels_of, ramped

TREES = {
    'st-frangipani-low': ('frangipani', (8, 95, 73, 153)),
    'st-frangipani-young': ('frangipani', (84, 57, 175, 153)),
    'st-frangipani': ('frangipani', (185, 36, 317, 153)),
    'st-frangipani-old': ('frangipani', (324, 11, 536, 153)),
    'st-frangipani-bent': ('hill-stones', (88, 116, 200, 214)),
    'st-fern': ('front-plants', (3, 66, 74, 123)),
    'st-broad-leaf': ('front-plants', (77, 62, 146, 123)),
    'st-tall-grass': ('front-plants', (149, 80, 206, 123)),
    'st-moss-rocks': ('front-plants', (210, 71, 286, 123)),
    'st-old-root': ('front-plants', (288, 73, 371, 123)),
    'st-vine': ('front-plants', (491, 36, 538, 137)),
}
STONES = {
    'st-lintel': ('hill-stones', (8, 48, 102, 89)),
    'st-bricks': ('hill-stones', (119, 28, 208, 89)),
    'st-finial': ('hill-stones', (222, 26, 273, 89)),
    'st-wall-stump': ('hill-stones', (286, 20, 409, 89)),
    'st-pillar-leaning': ('hill-stones', (18, 121, 67, 214)),
}
CAMP = {
    'st-shelter': (137, 129, 294, 202),
    'st-palisade': (237, 33, 306, 107),
    'st-kegs': (56, 143, 118, 202),
    'st-toll-bar': (8, 36, 115, 107),
}
FIRE = (305, 125, 383, 205)
# as tall as a raider and a half
FIRE_SHARE = 0.72
FLAME = (18, 39, 36, 51)


def toll_bar():
    """The raiders' bar, its arm swung up over the heads, shorter and more level than it was painted."""
    source = pixels_of(cut('camp-things', CAMP['st-toll-bar']))
    arm = source[:, :52].copy()
    arm = np.concatenate([arm[:, :14], arm[:, 32:]], axis=1)
    arm[:, :14] = np.roll(arm[:, :14], 6, axis=0)
    width = arm.shape[1]
    for x in range(width):
        arm[:, x] = np.roll(arm[:, x], (width - x) // 7, axis=0)

    return picture_of(np.concatenate([arm, source[:, 52:]], axis=1))


def flaming(picture, beat):
    """The flame under the pot leaning and leaping a little, its stones and its pot still."""
    left, top, right, bottom = FLAME
    pixels = pixels_of(picture)
    flame = pixels[top:bottom, left:right].copy()
    hot = (flame[..., 0] > 190) & (flame[..., 1] > 90) & (flame[..., 3] > 0)
    out = pixels[top:bottom, left:right]
    for y in range(bottom - top - 5):
        move = int(round(np.sin(beat * 1.57 + y * 0.9) * (1.6 - y * 0.1)))
        out[y][hot[y]] = 0
        moved = np.roll(hot[y], move)
        out[y][moved] = np.roll(flame[y], move, axis=0)[moved]

    return picture_of(pixels)


def main():
    for name, (sheet, box) in TREES.items():
        keep(name, olive(cut(sheet, box)), 20)
    for name, (sheet, box) in STONES.items():
        stone = olive(cut(sheet, box))
        stone = ramped(stone, LATERITE) if name == 'st-bricks' else stone
        keep(name, mossed(stone, len(name), 0.22, 3), 16)
    for name, box in CAMP.items():
        keep(name, toll_bar() if name == 'st-toll-bar' else cut('camp-things', box), 16)

    fire = folded(cut('camp-things', FIRE), 16)
    fire = shrunk(fire, width=round(fire.width * FIRE_SHARE))
    keep('st-cooking-fire', colours=16, frames=[flaming(fire, beat) for beat in range(4)])


if __name__ == '__main__':
    main()
