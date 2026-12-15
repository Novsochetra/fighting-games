"""Preah Vihear's tile kits cut from its block sheets (`pv-tile-<kit>-blocks` and `-b`, from
`pv_blocks_batch.py`) by Koh Ker's cutter (`koh-ker/scripts/kk_blocks.py`), so each kit has one
palette, one light and one stone size. The fringe row hangs from the kit's own fringe paintings
(`pv-tile-<kit>-fringe`, `-b` to `-h`) where one hangs. What is Preah Vihear's own is passed in:
the paintings, each kit's depth shade (`tiles.KIT_OPTIONS`) and the ramps it is folded toward.

    python3 pv_blocks.py <kit> [folder]   writes <folder>/kit-pv-<kit>.png and, with no folder,
                                          ../out/blocks/ with a preview beside it
"""
import sys
from pathlib import Path

from koh_ker_cutter import imported
from pv_cut import PAINTINGS
from ramps import ramp, toward_ramps
from tiles import KIT_OPTIONS

kk_blocks, kk_blocks_fringe, kk_blocks_tone, kk_kits = imported(
    ['kk_blocks', 'kk_blocks_fringe', 'kk_blocks_tone', 'kk_kits'],
)

OUT = Path(__file__).resolve().parent.parent / 'out/blocks'
SHEET_SEEDS = ('', '-b')
FRINGE_SEEDS = ('', '-b', '-c', '-d', '-e', '-f', '-g', '-h')
# each zone's materials and light (build spec 0.4): what a kit's colours lean toward and its floor
KIT_RAMPS = {
    'pv-foot': ('laterite', 'sandstone', 'timber', 'growth', 'slate'),
    'pv-stairs': ('slate', 'sandstone', 'light', 'growth'),
    'pv-cause': ('laterite', 'slate', 'sandstone', 'light'),
    'pv-edge': ('slate', 'sunset', 'light', 'growth'),
}
# how far a fold leans the kit's colours toward its ramps: Koh Ker's, as the sheets are alike
TOWARD = 0.3

def paintings(name, kind, seeds):
    paths = [PAINTINGS / f'pv-tile-{name.removeprefix("pv-")}-{kind}{seed}_00001_.png' for seed in seeds]

    return [path for path in paths if path.exists()]


def block_kit(name, sheets=None, fringes=None):
    found, palette = kk_blocks.readable_sheets(sheets or paintings(name, 'blocks', SHEET_SEEDS))
    fringes = paintings(name, 'fringe', FRINGE_SEEDS) if fringes is None else fringes
    hanging = kk_blocks_fringe.hanging_cells(fringes, palette)

    atlas = kk_blocks.stitched(kk_blocks.kit_rows(KIT_OPTIONS[name]['depthShade'], kk_blocks_tone.matched(found[:2], palette), hanging))
    colours = ramp(*KIT_RAMPS[name])

    return kk_kits.floored(toward_ramps(atlas, TOWARD, colours), colours)


def from_sheet_or_strips(name, make):
    return block_kit(name) if paintings(name, 'blocks', SHEET_SEEDS) else make()


if __name__ == '__main__':
    (kk_blocks_preview,) = imported(['kk_blocks_preview'])

    kit = f'pv-{sys.argv[1]}'
    folder = Path(sys.argv[2]) if len(sys.argv) > 2 else OUT
    atlas = block_kit(kit)

    folder.mkdir(parents=True, exist_ok=True)
    atlas.save(folder / f'kit-{kit}.png')
    if len(sys.argv) <= 2:
        kk_blocks_preview.preview(atlas).save(folder / f'preview-{kit}.png')

    print(folder / f'kit-{kit}.png')
