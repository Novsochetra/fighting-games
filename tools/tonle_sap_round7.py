"""Cut the Tonle Sap round 7 Krea paintings to game size.

    python3 tools/tonle_sap_round7.py <paintings> [<out>]

reads the round 7 paintings (`scripts/batch20.json`, made on the RunPod pod; they stay off the
repository like every round's) and writes the keyed cut-outs of the ones kept to
concepts/stages/tonle-sap/game-size/r7/, at round 6's crocodile scale, so every pose of him swaps
with the others at one size. `tools/croc_king_sheet.py` builds his sheet from them.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from painting_layers import key  # noqa: E402
from tonle_sap_round5 import pure_keyed  # noqa: E402
from tonle_sap_round6 import CROC  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'concepts/stages/tonle-sap/game-size/r7'
# the bite, four strides of the jaws rush, the tail whip's four beats, two flinches and three dazes;
# the whip's other takes ran their tails off the painting's edge
KEPT = [
    'r7-croc-bite-open',
    'r7-croc-rush-a', 'r7-croc-rush-b', 'r7-croc-rush-c', 'r7-croc-rush-d',
    'r7-croc-whip-a', 'r7-croc-whip-b', 'r7-croc-whip-c-sting', 'r7-croc-whip-d',
    'r7-croc-hurt-a', 'r7-croc-hurt-b',
    'r7-croc-dazed-a', 'r7-croc-dazed-b', 'r7-croc-dazed-c',
]


def cut(paintings, out):
    out.mkdir(parents=True, exist_ok=True)
    for name in KEPT:
        pure = out / f'{name}.pure.png'
        pure_keyed(paintings / f'{name}.png', pure)
        key(pure, out / f'{name}.png', CROC)
        pure.unlink()
        print(name, 'keyed at', CROC)


if __name__ == '__main__':
    cut(Path(sys.argv[1]), Path(sys.argv[2]) if len(sys.argv) > 2 else OUT)
