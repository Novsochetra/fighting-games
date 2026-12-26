"""What stands on the Drowned Causeway in its own painted stone: the great gate behind the span
(`cw-gate`, ../chatgpt/rework/c-gate.png) and the two broken pillars the stepping decks lie on
(`cw-pier-low`, `cw-pier-high`, c-arches.png). Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_gate.py"""
from PIL import Image

from np_art import save
from np_settle import settled
from np_zone_causeway_painted import drowned, masonry, stone, walked

ROAD = 184
# how near two of a stone's colours may lie before they are one
NEAR = 0.02
# the rows of a pillar's cap stone, which is walked on
CAP = 8


def pillar(width, box, courses, deck):
    """A painted pillar whose lit cap edge is the deck, `courses` [(from, to)] of the painting under it."""
    left, right = box
    whole = walked(stone('c-arches', width), masonry('c-arches', width), courses[0][0] + CAP)
    rows = [whole.crop((left, top, right, foot)) for top, foot in courses]
    out = Image.new('RGBA', (right - left, sum(row.height for row in rows)))
    top = 0
    for row in rows:
        out.paste(row, (0, top))
        top += row.height

    return drowned(out, ROAD - deck)


def alone(picture):
    return picture.crop(picture.getchannel('A').getbbox())


PICTURES = {
    'cw-gate': lambda: alone(masonry('c-gate', 192)),
    'cw-pier-low': lambda: pillar(350, (103, 136), [(149, 206)], 48),
    # one course comes twice, with another between
    'cw-pier-high': lambda: pillar(320, (167, 217), [(124, 165), (147, 156), (165, 187)], 64),
}

if __name__ == '__main__':
    for name, made in PICTURES.items():
        picture = settled(made(), NEAR)
        print(save(picture, f'dress/{name}.png').name, picture.size)
