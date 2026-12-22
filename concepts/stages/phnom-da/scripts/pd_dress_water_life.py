"""What lives in the fields, on the flood and in the village. Each animal's frames are of one size and
stand on one foot line; a frame repeated in the data table is the animal resting."""
import numpy as np
from PIL import Image

from pd_dress_water_alight import afloat
from pd_dress_water_bamboo import letters
from pd_dress_water_finish import no_pink, outlined, split_toned
from pd_dress_water_motion import same_size, shadowed
from pd_dress_water_tools import cut

EARTH = (22, 28, 20)
AIR = {'shadow': (46, 54, 56), 'light': (238, 228, 202), 'amount': 0.12, 'saturation': 0.9}


def animal(name, number, width, colours=12, clean=no_pink, **how):
    return outlined(clean(split_toned(cut(name, number, width, colours, **how), **AIR)))


def as_it_is(picture):
    """A hen's comb is as red as what the backdrop leaves on an edge: it stays."""
    return picture


def on_ground(frames, spread=1):
    return [shadowed(frame, EARTH, spread) for frame in same_size(frames)]


def nudged(picture, box, down=0, right=0):
    """A part of an animal moved a pixel: a head that dips, a tail that flicks."""
    left, top, far, low = box
    pixels = np.asarray(picture).copy()
    part = pixels[top:low, left:far].copy()
    pixels[top:low, left:far] = 0
    rows, columns = np.nonzero(part[..., 3])
    for row, column in zip(rows, columns):
        y, x = top + row + down, left + column + right
        if 0 <= y < pixels.shape[0] and 0 <= x < pixels.shape[1]:
            pixels[y, x] = part[row, column]

    return Image.fromarray(pixels)


DRAGONFLY = {'r': (196, 66, 36), 'd': (112, 34, 28), 'w': (226, 222, 196), 'g': (150, 160, 150), 'i': (24, 20, 20)}
WINGBEATS = [
    ['....w.w..', '...gw.wg.', '....gwg..', 'dddrrrrri', '.........', '.........'],
    ['.........', '...wwwww.', '....gwg..', 'dddrrrrri', '.........', '.........'],
    ['.........', '.........', '....g.g..', 'dddrrrrri', '...gwgwg.', '....w.w..'],
    ['.........', '...wwwww.', '....gwg..', 'dddrrrrri', '.........', '.........'],
]
SNAKE = {'y': (206, 190, 128), 'b': (70, 58, 40), 'i': (22, 20, 18), 'w': (214, 206, 182), 'e': (240, 226, 160)}
SWIMMING = [
    ['................iii.', '...............iyybi', '..............iybiei', '..iii....iii..iyyi..', '.ibyyi..iybbi.ibi...', 'iybibyiiybiybiiyi...', '.w.ww.www.ww.www.ww.'],
    ['...............iii..', '..............iyybi.', '.............iybiei.', '....iii....iiiyyi...', '..iiyybi..ibyybbi...', 'iibbiiybiiybiibyi...', 'w.ww.www.ww.www.ww..'],
    ['................iii.', '...............iyybi', '..............iybiei', '.iii...iii....iyyi..', 'iybbi.iyybi..iybi...', 'iibyiiybibyiiybyi...', '.ww.w.ww.www.w.www..'],
]


def bird(sitting, flying, foot):
    """A bird that sits and takes off, every frame on one canvas over one foot line, as the engine's
    `bolts` wants it: its `sitting` frames (shadow or rings and all) first, then its flight."""
    width = max(frame.width for frame in [*sitting, *flying])
    height = max(max(frame.height for frame in sitting), max(frame.height for frame in flying) + foot)
    frames = []
    for frame, under in [*((frame, 0) for frame in sitting), *((frame, foot) for frame in flying)]:
        canvas = Image.new('RGBA', (width, height))
        canvas.alpha_composite(frame, ((width - frame.width) // 2, height - under - frame.height))
        frames.append(canvas)

    return frames


def heron():
    """0-1 it stands and draws its neck in, 2 crouches, 3 wings up, 4 wings down."""
    stood, crouched, up, down = (animal('life-heron', number, width) for number, width in ((1, 16), (2, 27), (0, 25), (3, 25)))
    drawn_in = nudged(stood, (0, 0, stood.width, 7), down=1)

    return {'heron': bird([shadowed(frame, EARTH, 1) for frame in (stood, drawn_in, crouched)], [up, down], 4)}


def ducks():
    pair = 'life-ducks'
    hen = animal(pair, None, 15, box=(5, 16, 38, 35))
    flying = [animal(pair, 3, 20), animal(pair, 4, 21)]

    return {
        'duck': bird(afloat(hen), flying, 3),
        'drake': afloat(animal(pair, 5, 17)),
        'ducklings': afloat(animal(pair, 2, 32)),
    }


def buffalo():
    looking, grazing, calf = animal('life-buffalo', 0, 54), animal('life-buffalo', 1, 47), animal('life-buffalo', 2, 23)
    wide = Image.new('RGBA', looking.size)
    wide.alpha_composite(grazing, (0, looking.height - grazing.height))
    flick = nudged(wide, (0, 8, 4, 24), right=-1)

    return {
        'buffalo': on_ground([wide, flick, looking]),
        'calf': on_ground([calf, nudged(calf, (0, 4, 3, 12), right=-1)]),
    }


def village_animals():
    rooster = animal('life-village', 4, 11, clean=as_it_is)
    cat, prowling = animal('life-village', 5, 12), animal('life-village', 6, 15)
    piglet = animal('life-village', 7, 14)

    return {
        'rooster': on_ground([rooster, nudged(rooster, (6, 0, 11, 6), down=1)]),
        'cat': on_ground([cat, nudged(cat, (0, 3, 4, 8), right=1)]),
        'cat-prowling': on_ground([prowling])[0],
        'piglet': on_ground([piglet, nudged(piglet, (9, 0, 14, 7), down=1)]),
    }


def small_life():
    small = 'life-small'
    frog, leap = animal(small, 0, 11), animal(small, 1, 12)
    gecko, other = animal(small, 4, 14), animal(small, 5, 15)
    perched, diving = animal(small, 7, 13), animal(small, 8, 14)
    fish = animal(small, 9, 13)

    return {
        'frog': on_ground([frog, nudged(frog, (0, 0, frog.width, 3), down=1)]),
        'frog-leap': same_size([leap, frog]),
        'gecko': [frame.rotate(90, expand=True) for frame in same_size([gecko, other])],
        'kingfisher': same_size([perched, nudged(perched, (0, 0, perched.width, 5), down=1), diving]),
        'fish': same_size([fish.rotate(90, expand=True), fish, fish.rotate(-90, expand=True)], anchor='middle'),
        'dragonfly': [letters(rows, DRAGONFLY) for rows in WINGBEATS],
        'swallow': same_size([animal(small, 10, 15), animal(small, 11, 15)]),
        'snake': [letters(rows, SNAKE) for rows in SWIMMING],
    }


def life_pieces():
    return {**heron(), **ducks(), **buffalo(), **village_animals(), **small_life()}
