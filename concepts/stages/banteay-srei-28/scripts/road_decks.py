"""The village's timber decks over the road's drain and its sluice, off one sheet, so they share their
colours.

    decks/sdDrainDeck128.png, decks/sdSluiceDeck132.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_decks.py
"""
import numpy as np
from PIL import Image

from sd_art import CACHE, MISSION, painting, pieces, save

SOURCE = MISSION / 'chatgpt/ground/decks.png'

# the sheet's width at which its middle deck is as wide as the drain
ACROSS = 181
COLOURS = 16
# where a plank of the long deck begins, so its part over the sluice starts on a joint
JOINT = 40


def warmer():
    """The old planks are a rosy grey as painted; they turn to a plain brown one before Pixelize."""
    rgb = np.asarray(Image.open(SOURCE).convert('RGB')).astype(float)
    red, green, blue = np.moveaxis(rgb, -1, 0)
    wood = ~((red > 150) & (blue > 150) & (green < 110))[..., None]
    out = CACHE / 'toned-road-decks.png'
    toned = np.where(wood, rgb * [1.0, 0.98, 0.86], rgb)
    Image.fromarray(toned.clip(0, 255).astype(np.uint8)).save(out)

    return out


def part(deck, left, width):
    return deck.crop((left, 0, left + width, deck.height))


if __name__ == '__main__':
    decks = sorted(pieces(painting(warmer(), ACROSS, COLOURS), smallest=200), key=lambda deck: -deck.width)
    save(part(decks[1], 0, 128), 'decks/sdDrainDeck128.png')
    save(part(decks[0], JOINT, 132), 'decks/sdSluiceDeck132.png')
