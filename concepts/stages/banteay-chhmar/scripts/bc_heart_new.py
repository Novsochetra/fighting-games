"""The Fallen Heart's stages, niches and the great things in its ground, cut from ChatGPT's three paintings of them
(chatgpt/heart-stages, heart-niches and heart-ground).

    ~/flux3-env/bin/python -B bc_heart_new.py
"""
from PIL import Image

from bc_art import MISSION, graded, painting, pieces, save

PAINTED = MISSION / 'chatgpt'
AIR = (0.86, 0.98, 1.0)
DECK = 64
# the great things in the ground, the widest first
GROUND = ('lintel', 'fern-bed', 'lotus', 'face', 'spring', 'root-nest')


def cut(name, width, colours=40):
    return [graded(piece, AIR, 0.92) for piece in pieces(painting(PAINTED / f'{name}.png', width, colours))]


def deck(stage):
    """A deck's picture is as wide as its walk, set in the middle."""
    canvas = Image.new('RGBA', (max(DECK, stage.width), stage.height))
    canvas.alpha_composite(stage, ((canvas.width - stage.width) // 2, 0))

    return canvas


def main():
    logs, blocks, trestle = cut('heart-stages', 240)
    for name, stage in (('bcLogStage64', logs), ('bcBlockStage64', blocks), ('bcTrestleStage64', trestle)):
        print(name, save(deck(stage), f'decks/{name}.png').name, stage.size)

    for i, niche in enumerate(cut('heart-niches', 262)):
        print('niche', i, niche.size, save(niche, f'dress/he-niche-{i}.png').name)

    ground = sorted(cut('heart-ground', 330), key=lambda piece: -piece.width)
    for name, piece in zip(GROUND, ground):
        print(name, piece.size, save(piece, f'dress/he-{name}.png').name)


if __name__ == '__main__':
    main()
