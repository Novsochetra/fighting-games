"""Writes what goes with the Hive Titan into assets/sprites/fx/: the ball he spits, the burst on the floor, the flames of
his thrusters, his last blast and the pieces of his wreck, all cut from ChatGPT's paintings (chatgpt/fx-*.png,
wreck.png) and put onto the game's pixels by Pixelize. The sizes stand in src/data/hive-titan-fx-sprites.js."""
from PIL import Image

from bc_art import GAME, MISSION, painting, trimmed
from bc_hive_titan_tones import in_scene
from bc_pieces import pieces

FX = GAME / 'sprites/fx'
COLOURS = 32


def cells(name, across, down, wide):
    """the frames of a painting whose cells are `wide` pixels across once it is on the game's pixels"""
    picture = in_scene(painting(MISSION / 'chatgpt' / f'{name}.png', wide * across, COLOURS, 'violet'))
    tall = picture.height // down

    return [picture.crop((x * wide, y * tall, (x + 1) * wide, (y + 1) * tall))
            for y in range(down) for x in range(across)]


def common_box(frames):
    boxes = [frame.getchannel('A').getbbox() for frame in frames]

    return (min(box[0] for box in boxes), min(box[1] for box in boxes),
            max(box[2] for box in boxes), max(box[3] for box in boxes))


def strip(frames, name):
    wide, tall = frames[0].size
    sheet = Image.new('RGBA', (wide * len(frames), tall))
    for i, frame in enumerate(frames):
        sheet.alpha_composite(frame, (i * wide, 0))
    sheet.save(FX / f'{name}.png', optimize=True)
    print(name, 'frame', (wide, tall), 'frames', len(frames))


def even(frames, name):
    box = common_box(frames)
    strip([frame.crop(box) for frame in frames], name)


def on_middle(frames, size, foot=None):
    """each frame's drawing in the middle of a cell, on `foot` or about its middle"""
    placed = []
    for frame in frames:
        drawing = trimmed(frame)
        cell = Image.new('RGBA', size)
        top = foot - drawing.height if foot else (size[1] - drawing.height) // 2
        cell.alpha_composite(drawing, ((size[0] - drawing.width) // 2, max(0, top)))
        placed.append(cell)

    return placed


def flame(frame, way, size):
    """a flame that points down, its mouth in the middle of a square cell, turned the way it goes"""
    drawing = trimmed(frame)
    cell = Image.new('RGBA', (size, size))
    cell.alpha_composite(drawing, ((size - drawing.width) // 2, size // 2))
    turns = {'Down': 0, 'Up': 180, 'Side': 90, 'Lean': 135}

    return cell.rotate(turns[way], Image.NEAREST)


def jets(name, short, full):
    # the longest of the six reach over half the screen
    small, big = (cells(name, 6, 1, wide)[2:5] for wide in (short, full))
    size = 2 * max(trimmed(frame).height for frame in big)
    for way in ('Down', 'Up', 'Side', 'Lean'):
        even([flame(frame, way, size) for frame in small + big], f'hiveTitanJet{way}')
        frames = [flame(frame, way, size) for frame in small + big]
        box = common_box(frames)
        print('  mouth at', size // 2 - box[0], size // 2 - box[1])


def wreck(wide, size):
    found = pieces(in_scene(painting(MISSION / 'chatgpt/wreck.png', wide, COLOURS, 'violet')))
    assert len(found) == 12, len(found)
    turned = [piece.rotate(-90 * turn, expand=True) for piece in found for turn in range(4)]
    strip(on_middle(turned, (size, size), size), 'hiveTitanWreck')


if __name__ == '__main__':
    even(cells('fx-orb-2', 3, 2, 60), 'hiveTitanOrb')
    even(cells('fx-burst-2', 4, 2, 128), 'hiveTitanBurst')
    jets('fx-jet-2', 28, 42)
    strip(on_middle(cells('fx-blast', 4, 2, 248), (248, 248)), 'hiveTitanBlast')
    strip(on_middle(cells('fx-blast', 4, 2, 84), (84, 84)), 'hiveTitanPop')
    wreck(300, 80)
