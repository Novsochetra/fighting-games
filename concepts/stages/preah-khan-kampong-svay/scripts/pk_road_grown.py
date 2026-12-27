"""The white tree of the Laterite Road, over the spirit house, a cloth tied round it as a tree with a spirit has. Its last red
leaves sway: `pk_road_sway.py`.

    ~/flux3-env/bin/python pk_road_grown.py
"""
import numpy as np

from pk_shared_flames import drawn_with
from pk_shared_lib import is_teal, onto_ramp, painting, set_on, trimmed
from pk_shared_save import save
from pk_road_sway import leafless
from pk_sheet_runs import unspecked

TREE, RUIN = (72, 8, 199, 162), (24, 134)
TRUNK, FOOT_WIDE = 72, 13
BARK_SHADE = ('1e2a30', '2c3e42', '42565a', '5e6e6a', '8a8874')
# a faded saffron cloth, knotted on the sunny side: its columns are the trunk's, 8 rows of it
CLOTH_INKS = {'k': '4a2e20', 'd': '8a4e24', 'm': 'b87430', 'l': 'd89a44', 'h': 'f0c468'}
CLOTH = (
    '.kkkkkkkkkkkkkk..', 'kdddmmllhhllhhlk.', 'kddmmmlmhhlhhllk.', 'kdddmmmllhlhhmlkk', 'kddmdmmllmlhhllhk',
    'kdddmmmlmhllhhlhk', '.kddmmllmlhhllkhk', '..kkkkkkkkkkkk.kh', '..............khk', '..............kmk', '..............kk.',
)
CLOTH_AT = (61, 106)
# the painter's rosy twigs, in the bark's own browns
BARK = ('4a3a34', '6e5444', '94745a', 'b8966e', 'dabd8c')


def is_rosy(art):
    red, green, blue = (art[..., i] for i in range(3))

    return (red > green * 1.12) & (blue > green * 0.84) & (red > 70)


def calm_teal(art, ramp=BARK_SHADE):
    return onto_ramp(onto_ramp(art, ramp, is_teal), BARK, is_rosy)


def white_tree():
    art = painting('pk-road-mid', TREE)
    # the corner of the ruin beside it
    art[RUIN[1]:, :RUIN[0]] = 0
    # the grass at its foot was painted for sand: the road has its own
    across = np.arange(art.shape[1])
    far = (across < TRUNK - FOOT_WIDE) | (across > TRUNK + FOOT_WIDE - 3)
    art[130:, far] = 0
    art = calm_teal(unspecked(trimmed(art)))

    return set_on(art, drawn_with(CLOTH, CLOTH_INKS), *CLOTH_AT)


def main():
    tree = leafless(white_tree())
    save(tree, 30, {'saturation': 0.92, 'brightness': 0.97, 'dusk': 0.2}, hanging=[name for name in tree if 'leaves' in name])


if __name__ == '__main__':
    main()
