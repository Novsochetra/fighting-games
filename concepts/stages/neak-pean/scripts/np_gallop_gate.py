"""The last great picture of the ride and the first of the next zone: the old fig over the broken gate with
the bank it stands on, whole in one painting, `chatgpt/rework/g-landing.png`. The scenes of the lake and of
the Causeway meet behind its trunk (`cutAt` in neak-pean-scene-gallop.js), and both zones lay this one
picture, each on its own side of the border.

At 4 of the painting's px to one of the game's the crown would stand 19 rows over the top of the screen; at
5 all of it has sky round it, the door is the height of two men and the trunk 39 px thick, as ordered."""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, GAME, trimmed
from np_gallop_own import REWORK, own_pixels, without_pink
from np_planes import calmed
from np_settle import eyes, settled
from np_touch import lay

PITCH = 5
TREE = 'backdrops/neak-pean/dress/gl-gate-tree.png'
# the picture's row that is walked on, and the column in the trunk where the scenes meet
WALK, TRUNK = 163, 150
# the painter's tone and what the morning over the pale stone makes of it: bark, then the stones' lights,
# then the leaves and the moss. No darkest one is black
TONES = [
    ((3, 3, 13), (40, 42, 37)), ((22, 22, 23), (46, 46, 40)), ((41, 33, 32), (55, 52, 46)), ((56, 43, 39), (69, 63, 54)),
    ((74, 51, 48), (85, 74, 62)), ((92, 67, 56), (101, 88, 72)), ((115, 82, 67), (121, 105, 85)),
    ((133, 97, 77), (139, 122, 97)), ((153, 112, 87), (157, 138, 108)),
    ((196, 144, 102), (182, 163, 122)), ((217, 167, 122), (196, 178, 134)), ((244, 202, 157), (210, 195, 150)),
    ((49, 39, 34), (54, 57, 48)), ((75, 59, 47), (71, 74, 56)), ((119, 100, 63), (99, 102, 69)),
    ((142, 120, 60), (117, 119, 72)), ((171, 145, 91), (144, 142, 94)), ((194, 165, 102), (163, 157, 105)),
]
NEAR = 0.02
# the room behind the door (left, top, right, foot), an even width as a piece is placed by its middle, and
# how light its wall is where the day falls on it
ROOM, DAY = (84, 95, 120, 124), 0.5
# the leaves over the broken roof, whose shadow the day brings in: a patch of the crown, and how far it
# has moved in each frame
LEAVES, DRIFT = (112, 28), (0, 1, 2, 1)


def toned(picture):
    """Each colour moves as the painter's tones nearest to it do."""
    pixels = np.asarray(picture).copy()
    solid = pixels[..., 3] > 0
    colours, index = np.unique(pixels[solid][:, :3], axis=0, return_inverse=True)
    painted, wanted = (np.array(side, float) for side in zip(*TONES))
    away = np.linalg.norm(eyes(colours)[:, None] - eyes(painted)[None], axis=2)
    weight = (away ** 2 + 1e-5) ** -1.5
    moved = colours + weight @ (wanted - painted) / weight.sum(axis=1, keepdims=True)
    pixels[solid, :3] = np.clip(moved, 0, 255).round()[index.reshape(-1)]

    return Image.fromarray(pixels)


def lighter(pixels, by=1.13):
    return np.clip(pixels[..., :3] * by, 0, 255).round().astype(np.uint8)


def daylight(tree):
    """The patch of day on the room's wall as the hand left it, the shadow of the crown's leaves going over
    it by a pixel."""
    wall = np.asarray(tree.crop(ROOM))
    lit = (wall[..., 3] > 0) & (eyes(wall[..., :3])[..., 0] > DAY)

    left, top, right, foot = ROOM
    leaves = np.asarray(tree)
    for frame, drift in enumerate(DRIFT):
        x, y = LEAVES
        shade = leaves[y:y + foot - top, x + drift:x + drift + right - left]
        free = lit & (eyes(shade[..., :3])[..., 0] > DAY)
        out = np.zeros_like(wall)
        out[free] = np.dstack([lighter(wall), wall[..., 3]])[free]
        Image.fromarray(out).save(BACKDROPS / f'dress/gl-gate-day-{frame}.png', optimize=True)


def centred(tree):
    """A piece is placed by its middle: here that is the column where the scenes meet."""
    half = max(TRUNK, tree.width - TRUNK)
    out = Image.new('RGBA', (2 * half, tree.height))
    out.alpha_composite(tree, (half - TRUNK, 0))

    return out


def main():
    painted = trimmed(without_pink(own_pixels(REWORK / 'g-landing.png', PITCH, exact=True)))
    tree = calmed(settled(toned(painted), NEAR))
    out = centred(tree)
    out.save(GAME / TREE, optimize=True)
    lay(TREE)
    daylight(Image.open(GAME / TREE).convert('RGBA'))
    bare = int((np.asarray(tree)[..., 3] == 0)[:, TRUNK].sum())
    print(out.size, 'sink', tree.height - WALK, 'bare rows over the trunk', bare, len(out.getcolors(1 << 20)), 'colours')


if __name__ == '__main__':
    main()
