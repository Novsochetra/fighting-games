"""What the left end needs of the Dry Baray before it: the new stones that reach into it, and the face tower's low halls, shorter, so
that none looks out past the broken end of the wall.

The old picture of the tower lies in `build/rework/old/ends-left`. The painted stones go on past the zone's first column, but each zone's
sheet is cut there: `painted-join` is laid by the baray's list, right against `painted-west`."""
import numpy as np
from PIL import Image

from pk_sheet import OUT as GAME
from pk_sheet import ROOT, picture_of
from pk_wall_left_dusk import DUSK_JOINTS
from pk_wall_left_ground import stones
from pk_wall_left_wall import COLUMN
from pk_wall_painted_cut import FIRST, sheet, solid
from pk_wall_painted_save import cropped, save, written
from pk_wall_painted_stones import grown

OLD = ROOT / 'concepts/stages/preah-khan-kampong-svay/build/rework/old/ends-left'
# the zone's first column, the first row under the old landing's coping, and the baray's offset of its last column,
# the row he walks on there, and how far the stones are laid aside to be whole on a sheet
EDGE, UNDER_THE_COPING, BARAY_EDGE, LANDING_ROW, ASIDE = -150, 121, 1686, 112, 40
# the dark goes round the new stones so far, and shuts a gap between two of them that is no wider than twice this
ROUND, GAP = 2, 5
# the halls beside the face tower: the painted columns that stay
HALLS = np.r_[0:229, 267:274]


def old(name):
    return np.array(Image.open(OLD / f'{name}.png').convert('RGBA')).astype(float)


def join():
    """The stones that lie over the zone's first column, whole, with their own dark joint toward the old wall."""
    on, new = sheet(), stones(ASIDE)
    past = EDGE - COLUMN + ASIDE - FIRST
    new[:, past + 1:] = 0
    around = ~grown(~grown(solid(new), ROUND + GAP), GAP)
    on[around] = (*DUSK_JOINTS[0], 255)
    on[solid(new)] = new[solid(new)]
    on[:UNDER_THE_COPING] = on[:, past:] = 0

    return on


def halls():
    return old('baray-stung')[:, HALLS]


def beyond():
    tower = np.zeros_like(old('baray-stung'))
    shorter = halls()
    tower[:, :shorter.shape[1]] = shorter
    written(picture_of(tower), GAME / 'baray' / 'baray-stung.png')

    piece, column, row = cropped(join())
    save('painted-join', piece, 40)
    first = BARAY_EDGE + column - ASIDE + COLUMN - EDGE

    return f"THE BARAY: [{first}, 'painted-join', {LANDING_ROW - row - piece.shape[0]}]  // {piece.shape[1]} x {piece.shape[0]}, anchor left"
