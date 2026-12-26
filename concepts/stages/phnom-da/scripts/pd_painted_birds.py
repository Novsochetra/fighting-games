"""Phnom Da's birds that its own sheets do not have, cut from the paintings of other missions: what sits and takes
off has its ways of sitting first, then two beats of its wings, all on one canvas."""
import numpy as np

from pd_painted import FLIP, animal, far_birds, in_coat_of, nudged, packed

FAR = dict(sat=0.1, light=1.1, air=(190, 202, 206), share=0.6)
STORM = dict(sat=0.3, light=0.62)
RAIN = dict(sat=0.8, light=0.95)
UP, HALF_UP, BACK = ('bs-life-birds', 1, None), ('bs-life-birds', 3, None), ('bs-life-birds', 4, (24, 0, 48, 23))
# the yellow bill of the small dove that sits, for the one that flies
BILL = (10, 2, 11, 3)


def centred(size, picture, foot):
    return packed(size, (picture, (size[0] - picture.width) // 2, foot))


def off_in_the_coat_of(sits, **coat):
    """Two beats of its wings, to the right."""
    return [in_coat_of(animal(sheet, number, box=box, by=1.5), sits, **coat) for sheet, number, box in (HALF_UP, BACK)]


def far_egret(frame):
    """One of the far bank's white flock, heading left, its four beats, its head on one line."""
    sheet, number, box = (UP, HALF_UP, BACK, HALF_UP)[frame]

    return packed((12, 10), (animal(sheet, number, box=box, by=2, flip=True, **FAR), 0, 9))


def far_swallow(frame):
    return packed((8, 6), (animal('pv-life-swifts', (11, 12)[frame], sat=0.7, light=1.1, air=(92, 112, 132), share=0.35), 0, 5))


def storm_bird(frame):
    return far_birds(sat=0.3, light=0.75, air=(51, 56, 58), share=0.5)[frame]


def crow(size):
    """It sits, turns its head, draws it in; then up and away to the right."""
    sits = animal('pk-life-birds', 10, **STORM)
    head = (8, 0, 14, 4)
    ways = [sits, nudged(sits, head, right=-1), nudged(sits, head, down=1)]

    tall = size[1]
    beats = zip(off_in_the_coat_of(sits), (tall - 2, tall - 4))

    return [*(centred(size, way, tall - 1) for way in ways), *(centred(size, beat, foot) for beat, foot in beats)]


def cormorant():
    """On the rope post, its wings held out to dry."""
    dries = animal('np-life-birds', 2, box=(0, 0, 68, 46), by=2, sat=0.6)
    head = (13, 0, 28, 7)

    return [packed((34, 24), (way, 0, 23)) for way in (dries, nudged(dries, head, right=-1), nudged(dries, head, down=1))]


def drying(frame):
    return [*cormorant(), *crow((34, 24))[3:]][frame]


def dove(frame):
    """A small one, down out of the storm: it sits, looks round, sits closer; then two beats of its wings."""
    ways = [animal('pk-life-birds', number) for number in (12, 11, 14)]
    beats = off_in_the_coat_of(ways[0], warm=30)
    for beat in beats:
        beat.paste(ways[0].crop(BILL), (beat.width - 2, beat.height - 4))

    return centred((16, 16), [*ways, *beats][frame], 15 if frame < 3 else 12)


def bee_eater(frame):
    sits = animal('bc-life-birds', 5, by=2, flip=True, **RAIN)
    head = (sits.width // 2, 0, sits.width, 6)
    ways = [sits, nudged(sits, head, down=1), nudged(sits, head, right=-1)]
    beats = [animal('bc-life-birds', 6, box=box, by=2, flip=True, **RAIN) for box in ((0, 0, 41, 26), (0, 14, 41, 42))]

    return centred((20, 19), [*ways, *beats][frame], 18 if frame < 3 else 14)


def myna():
    """On the masons' stage: it stands, ducks its head, looks round; then two beats of its wings, to the right."""
    stands = animal('pk-life-birds', 10)
    head = (8, 0, 14, 4)
    ways = [stands, nudged(stands, head, down=1), nudged(stands, head, right=-1)]

    return [centred((21, 14), way, 13) for way in (*ways, *off_in_the_coat_of(stands))]


def terrace_mynas():
    """The mate on the raiders' heap looks the other way, down the road he comes by, its feet two rows up: a tell is
    drawn three rows down into its cover."""
    pair = myna()
    mate = [packed((21, 16), (frame.transpose(FLIP), 0, 13)) for frame in pair]

    return {f'{name}-{i}': frame for name, frames in (('myna', pair), ('myna-mate', mate)) for i, frame in enumerate(frames)}


def roof_egret(frame):
    """As pale as the house it sits the rain out on."""
    sits = animal('kr-life-wings', 8, by=2, sat=0.5, light=0.9, air=(152, 168, 168), share=0.2)
    way = (sits, nudged(sits, (0, 0, sits.width, 5), down=1), sits.transpose(FLIP))[frame]

    return np.asarray(packed((13, 15), (way, 0, 14)))


def door_duck(frame):
    """The duck in the duck house's door: it looks out, looks back in, dabs at the sill."""
    looks = animal('pd-life-ducks', 0, box=(46, 0, 68, 19), by=2, **RAIN)
    way = (looks, looks.transpose(FLIP), nudged(looks, (0, 0, looks.width, 5), down=1))[frame]

    return np.asarray(packed((11, 10), (way, 0, 9)))


def shaded_egret():
    """On its one leg in the great drain, dark against the light."""
    return animal('kr-life-wings', 8, by=2, flip=True, sat=0.3, light=0.46, air=(70, 60, 54), share=0.2)


VILLAGE_BIRDS = {
    **{f'dove-{i}': (lambda frame=i: np.asarray(dove(frame))) for i in range(5)},
    **{f'bee-eater-{i}': (lambda frame=i: np.asarray(bee_eater(frame))) for i in range(5)},
    **{f'roof-egret-{i}': (lambda frame=i: roof_egret(frame)) for i in range(3)},
    **{f'door-duck-{i}': (lambda frame=i: door_duck(frame)) for i in range(3)},
}
