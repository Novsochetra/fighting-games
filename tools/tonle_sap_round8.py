"""Cut the Tonle Sap round 8 Krea paintings of the Crocodile King to game size.

    python3 tools/tonle_sap_round8.py <paintings> [<out>]

reads the round 8 paintings (`scripts/batch21.json` and the rerolls in `scripts/batch22.json`,
made on the RunPod pod; they stay off the repository like every round's) and writes the keyed
cut-outs of the ones kept to concepts/stages/tonle-sap/game-size/r8/. `tools/croc_king_sheet.py`
builds his sheet from them, and `tools/pool_door.py` the door that closes Croc's Pool from the door's
cut-out.
"""
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from painting_layers import key  # noqa: E402
from tonle_sap_round5 import pure_keyed  # noqa: E402
from tonle_sap_round6 import CROC  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'concepts/stages/tonle-sap/game-size/r8'
# his standing pose and two crawl steps, seed 2641's take, cut to the lengths of the round 6 poses
# they replace, so the walk's alternate frames keep one size; the rush's stride to the length of
# the loop's other three strides, the only take of four whose tail and hind leg came whole and bare;
# the tail whip's slant, whose length changes with its tail, at round 7's scale like its other beats
KEPT = {
    'r8-croc-stand': 359,
    'r8-croc-crawl-a': 360,
    'r8-croc-crawl-b': 362,
    'r8b-croc-rush-a-s2633': 361,
    'r8-croc-whip-a': None,
}
DOOR = 'r8b-door-side-s2808'
# the door's painting cut through its plinth's top course, as deep below the step the hero runs on
# as the road's deck runs down to the water: the tower stands on its own stone there, not half on
# the raft's logs and half on the boardwalk's planks. Its top runs off the painting, so it is cut
# tall enough to rise past the screen's top
DOOR_BASE = 920
DOOR_SCALE = 0.44
# the painting's left edge is the foot of that step, the right one the painting's own: his tower
# runs off it, as it runs off the screen
DOOR_LEFT = 555


def length_of(cut_out):
    left, _, right, _ = Image.open(cut_out).getbbox()

    return right - left


def cut_door(paintings, out):
    pure = out / f'{DOOR}.pure.png'
    painting = Image.open(paintings / f'{DOOR}.png').convert('RGB')
    painting.crop((DOOR_LEFT, 0, painting.width, DOOR_BASE)).save(pure)
    pure_keyed(pure, pure)
    key(pure, out / f'{DOOR}.png', DOOR_SCALE)
    pure.unlink()
    print(DOOR, Image.open(out / f'{DOOR}.png').size)


def cut(paintings, out):
    out.mkdir(parents=True, exist_ok=True)
    cut_door(paintings, out)
    for name, length in KEPT.items():
        pure = out / f'{name}.pure.png'
        pure_keyed(paintings / f'{name}.png', pure)
        key(pure, out / f'{name}.png', CROC)
        if length:
            scale = CROC * length / length_of(out / f'{name}.png')
            key(pure, out / f'{name}.png', scale)
        pure.unlink()
        print(name, length_of(out / f'{name}.png'), 'px long')


if __name__ == '__main__':
    cut(Path(sys.argv[1]), Path(sys.argv[2]) if len(sys.argv) > 2 else OUT)
