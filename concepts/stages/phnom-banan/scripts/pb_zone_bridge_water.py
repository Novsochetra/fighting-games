"""The river as it lies under the Sangker bridge (`bridge-*` among the flood's sheets): deep teal, as the
painted river behind it ends, so that the water darkens all the way to us; gold light on its line and
few pale strokes. The sheets are cut by pb_air_water.py, only the colours are its own."""
from pb_air_tools import FRAMES
from pb_air_water import behind, far, line, line_at_things
from pb_art import BACKDROPS
from pb_zone_river_water import DEPTH, SHORE, sheet

LOOK = {
    'face': [(236, 222, 160), (122, 158, 126), (84, 128, 112)],
    'body': [(66, 110, 102), (54, 96, 92), (44, 82, 82), (34, 68, 70), (26, 55, 59)],
    'white': (255, 238, 184),
    'far': (0.3, (84, 132, 116)),
}


def build():
    # the Riverbank's own, stroke for stroke, or their join would be a line down the water
    sheets = {'clear-depth-0': sheet(DEPTH, 947), 'clear-shore-0': sheet(SHORE, 911)}
    for frame in range(FRAMES):
        sheets[f'flood-{frame}'] = behind('bridge-', LOOK, frame)
        sheets[f'flood-back-{frame}'] = far('bridge-', LOOK, frame)
        sheets[f'clear-line-{frame}'] = line(LOOK, frame)
        sheets[f'clear-meets-{frame}'] = line_at_things(LOOK, frame)

    return sheets


if __name__ == '__main__':
    for name, sheet in build().items():
        sheet.save(BACKDROPS / f'fx/bridge-{name}.png', optimize=True)
