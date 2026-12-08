"""A cap for the hoist's near lattice posts (`shaft-posts-near.png`), so their stack ends in the
hoist head's cross beam and not in a straight cut: drawn in the posts' own dark colours, its two
uprights' heads on the posts' own uprights. Writes `out/dress/shaft-post-cap.png` (38 x 14; its
bottom 3 rows overlap the post's top, the post 4 px in from the cap's left edge).
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
POST = HERE.parents[3] / 'apps/web/games/steel-and-dust/assets/backdrops/koh-ker/shaft-posts-near.png'
OUT = HERE.parent / 'out/dress/shaft-post-cap.png'
INSET = 4


def tones(post):
    solid = post[..., 3] > 0
    colours = post[solid][:, :3].astype(float)
    order = np.argsort(colours @ np.array([0.3, 0.59, 0.11]))

    return [tuple(int(channel) for channel in colours[order[int(len(order) * share)]]) for share in (0.08, 0.5, 0.92)]


def main():
    post = np.asarray(Image.open(POST).convert('RGBA'))
    dark, mid, light = tones(post)
    uprights = np.nonzero(post[0, :, 3] > 0)[0]
    lefts = [int(uprights[0]) + INSET, int(uprights[len(uprights) // 2]) + INSET]
    out = Image.new('RGBA', (38, 14))
    draw = ImageDraw.Draw(out)
    draw.rectangle((0, 2, 37, 9), fill=(*mid, 255))
    draw.line((0, 2, 37, 2), fill=(*light, 255))
    draw.line((0, 9, 37, 9), fill=(*dark, 255))
    for x in lefts:
        draw.rectangle((x, 10, x + 4, 13), fill=(*mid, 255))
        draw.line((x, 10, x, 13), fill=(*light, 255))
        draw.rectangle((x, 0, x + 4, 11), fill=(*light, 255))
        draw.line((x + 4, 0, x + 4, 11), fill=(*dark, 255))
        for y in (2, 5, 8):
            draw.line((x, y, x + 4, y), fill=(*dark, 255))
    out.save(OUT)
    print(out.size, lefts)


if __name__ == '__main__':
    main()
