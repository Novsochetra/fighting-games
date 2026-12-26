"""The falling water of the Four Pools out of the painted pieces: what the pours of the holy heads stand in,
the one uneven sheet out of the way in's weir (rework/w-falls-b), and the spray where the emptied pool's spout
strikes (the spout itself, the pours and the bends out of the mouths are `np_zone_pools_spouts`). The game
runs a body down by itself (`fall` in its data), so each is one picture as long as its round.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_water_pools.py
"""
from PIL import Image

from np_art import save
from np_water_bodies import landing
from np_water_falls import POOLS, fall, inked
from np_zone_pools_spouts import THREADS
from np_water_join import placed, turned
from np_water_pieces import crowns, feet


def foam(look):
    """What a fall stands in, its foot four rows over the picture's."""
    return landing(look * 2, (30, 18), 14, (15,))


def spray(look):
    """Where it strikes full water: a crown that rises, spreads and sinks."""
    crown = crowns()[(0, 1, 2, 3, 1, 0)[look]]
    crown = turned(crown) if look > 3 else crown

    return placed(crown, (34, 18), (17 - crown.width // 2, 17 - crown.height))


def burst(look):
    """Where the gush strikes: two of the painted feet, one behind the other."""
    size = (72, 34)
    out = Image.new('RGBA', size)
    for behind, piece in enumerate((turned(feet()[(look + 2) % 4]), feet()[look % 4])):
        left = 34 + behind * 4 - piece.width // 2
        out.alpha_composite(placed(piece, size, (left, 30 + behind * 3 - piece.height)))

    return out


# out from under the cap stone of the way in's weir, over its sill, down to the lake
WEIR = fall('dress/pool-fall', POOLS, 22, [('middle-a', 1, 0), ('single-a', 17, 30)],
            [('round', 1, 0), ('small', 14, 1)], [(8, 'burst'), (18, 'crown')])

# what they stand in, a step lighter than the threads and no more, or the eye goes to the foot
FOAM = ((206, 218, 190), *THREADS[1:])

PICTURES = {
    **{f'dress/pool-foam-{look}': lambda look=look: foam(look) for look in range(4)},
    **{f'dress/pool-spray-{look}': lambda look=look: spray(look) for look in range(6)},
    **{f'dress/pool-burst-{look}': lambda look=look: burst(look) for look in range(4)},
}


def main():
    for name, picture in WEIR.items():
        save(picture, f'{name}.png')

    for name, make in PICTURES.items():
        print(save(inked(make(), FOAM), f'{name}.png').name)


if __name__ == '__main__':
    main()
