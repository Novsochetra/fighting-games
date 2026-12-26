"""The carved stones the raiders stole, roped on a sledge (`cw-sledge`), out of ../chatgpt/rework/cw-sledge-b.png:
three big stones in the tone of the quay's own, on old brown wood.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_sledge.py"""
import numpy as np
from PIL import Image

from np_art import MISSION, painting, save, trimmed
from np_settle import settled
from np_zone_causeway_painted import tinted

# how wide the painting is cut, and the row its deck begins on: under it all is wood
WIDTH, DECK = 68, 28
# the painting's stone is as red as its wood: it goes to the quay's grey honey, the wood to the crane's brown
STONE = dict(multiply=(0.85, 0.92, 0.82), saturation=0.7)
WOOD = dict(multiply=(0.76, 0.86, 0.76), saturation=0.86)
ROPE = dict(multiply=(0.92, 1.0, 0.94), saturation=0.76)
# what is over the deck and yellower than this, as a share of its own light, is rope
HEMP = 0.52


def sledge():
    whole = trimmed(painting(str(MISSION / 'chatgpt/rework/cw-sledge-b.png'), width=WIDTH, colours=28))
    raw = np.asarray(whole).astype(float)
    rows = np.arange(whole.height)[:, None]
    rope = (raw[..., 0] - raw[..., 2] > HEMP * raw[..., 0]) & (raw[..., 0] > 150)
    out = tinted(whole, **STONE)
    for tone, mask in ((WOOD, (rows >= DECK) & ~rope), (ROPE, rope)):
        out.paste(tinted(whole, **tone), (0, 0), Image.fromarray(np.where(mask & (raw[..., 3] > 0), 255, 0).astype(np.uint8)))

    return settled(out, 0.02)


if __name__ == '__main__':
    picture = sledge()
    print(save(picture, 'dress/cw-sledge.png').name, picture.size)
