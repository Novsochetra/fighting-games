"""The temple's towers far off in the evening, as the door in the gallery's end shows them (bm_scene_field_evening.py): one
great lotus bud of stone, its stages close on each other and bulging as they come down, a stone leaf on every corner, a
lesser one beside it and the roof of a gallery between them. The light stands to their left."""
import numpy as np

from bm_kit_matter import ramp

# a step a figure, `0` the dark under a cornice and in a door: blue-grey away from the evening, gold where it looks at it
FAR_STONE = ramp('#4f6b73', '#718988', '#a0927a', '#cb9b57', '#eabf73')
# row by row, each in the middle of the tower
BUD = ('3', '432', '431', '43321', '33210', '4332110')
GREAT = (
    *BUD, '4.33211.1', '443322111', '44443322111', '321000000', '433200211', '433200211',
    '4.433200211.1', '4443322211111', '444444333222111', '3221000000000', *['4323320002111'] * 3,
    '4.4323320002111.1', '44433333222211111', '4444444433332221111', '32222100000000000', *['43323333200021111'] * 3,
    '4.43323333200021111.1', '444333333322221111111', '44444444444333322221111', '322222110000000000000', *['433323333320000021111'] * 9,
)
LESSER = ('3', '431', '321', '43211', '4433111', '21000', '43021', '43021', '4.43021.1', '444332111', '3210000', *['4330211'] * 9)
# each tower's middle and the row of its tip
TOWERS = ((LESSER, 1122, 100), (GREAT, 1105, 87))
# the gallery's roof: its first column, past its last, the row of its ridge
ROOF = (1086, 1130, 114)


def temple(row, column):
    """The step of its tones on every pixel, by the zone's rows and columns; NaN is sky."""
    tones = np.full(row.shape, np.nan)
    first, last, ridge = ROOF
    along = (column >= first) & (column < last) & (row >= ridge)
    tones[along] = np.select([row == ridge, row == ridge + 3, (column % 3 == 0) & (row < ridge + 3)], [3, 0, 1], 2)[along]
    for rows, middle, top in TOWERS:
        for down, figures in enumerate(rows):
            for across, figure in enumerate(figures, -(len(figures) // 2)):
                if figure != '.':
                    tones[(row == top + down) & (column == middle + across)] = int(figure)

    return tones
