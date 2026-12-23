"""The splashes, drawn by hand (a digit is a step of the water's ramp) with drops thrown on arcs over
them: a small one for a foot or a frog, a large one for a stone or a raider."""
import numpy as np

# how hard a drop is pulled back to the water, in pixels a frame a frame
PULL = 2.6

SMALL = (
    '''
    ..7.7..
    .76.67.
    7665667
    ''',
    '''
    7.......7
    .7..7..7.
    .67.6.76.
    .56666655
    ''',
    '''
    .7.....7..
    ..6.6.6...
    7665556677
    ''',
)
LARGE = (
    '''
    ....7.......7....
    ....67..7..76....
    ...7667.67.667...
    ...6656767766567.
    ..766555655655667
    ..655445545454556
    ''',
    '''
    .7...................7.
    .67.................76.
    ..67....7......7....67.
    ..667...67....76...766.
    ...667..667..7667.7665.
    ...5667.5667.666.7665..
    ....5666.566766676665..
    ....45666656665666554..
    .....4556656556655654..
    .....34455455455454.3..
    ......334434434344.3...
    7..7766666666666666667.
    ''',
    '''
    7...........................7
    ..7.......................7..
    .667...7..........7......76..
    ..6667..6..7.....76.....7665.
    ...56667...67...766..776665..
    .....556676.667.665766655....
    .......45566566566566554.....
    .........4455455455444.......
    ...7.....334434343433...7....
    7776677766666666666667776677.
    ''',
    '''
    ...7......................7....
    7......7...........7.........7.
    ..6..7...67.....76....7....6...
    ....566.7.5667665..76666.65....
    .77..45566..4554..65544....77..
    .667766665577666776655566666776
    ''',
    '''
    ....7..................7.......
    ..7......6...7...6........7....
    .5666.7766..6666..667.76665.7..
    7655667555666555666655566655677
    ''',
)


def tones_of(drawing):
    """A drawing's rows as tones, clear where it has a dot."""
    rows = [row.strip() for row in drawing.strip().splitlines()]
    wide = max(len(row) for row in rows)
    steps = {'.': np.nan}

    return np.array([[steps.get(mark) or float(mark) for mark in row.ljust(wide, '.')] for row in rows])


def stamped(tones, drawing, middle, foot):
    """A drawing laid with its last row on `foot`."""
    part = tones_of(drawing)
    top, left = foot + 1 - part.shape[0], middle - part.shape[1] // 2
    under = tones[top:top + part.shape[0], left:left + part.shape[1]]
    under[~np.isnan(part)] = part[~np.isnan(part)]


def thrown(tones, foot, drops, time):
    """Drops on their arcs: (how fast across, when each is highest, when it is thrown, whether it is a
    big one). A streak while it is quick, a dot at its height, a short dash where it lands."""
    for across, crest, late, big in drops:
        age = time - late
        if age <= 0:
            continue

        lands = age - 2 * crest
        row = round(foot - PULL * (crest * age - age ** 2 / 2))
        column = round(tones.shape[1] // 2 + across * min(age, 2 * crest))
        if 0 <= lands < 1.1:
            tones[foot, column - 1:column + 2] = 6
            tones[foot - 1, column] = 7
        elif lands < 0 and 0 <= row < foot and 0 <= column < tones.shape[1]:
            quick = abs(crest - age) > 0.9
            tones[row, column] = 7
            if big and quick and row + 1 < foot:
                tones[row + (1 if age < crest else -1), column] = 5
            elif big and column + 1 < tones.shape[1]:
                tones[row, column + 1] = 6


def splash(size, crowns, drops, foams):
    """The crowns in turn, and then only what falls back; `foams(tones, i, foot)` lays the ring."""
    frames, foot = [], size[1] - 3
    for i in range(foams.count):
        tones = np.full((size[1], size[0]), np.nan)
        foams.ring(tones, i, foot)
        if i < len(crowns):
            stamped(tones, crowns[i], size[0] // 2, foot)

        thrown(tones, foot, drops, i + 0.8)
        frames.append(tones)

    return frames
