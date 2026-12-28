"""The announcer's calls for Banteay Chhmar, by Koh Rong's `announcer_say.py`, and the clear call of
the road before it said again without "All clear!". The number is the place the road has on the branch,
so say them again with the new words when a merge moves it:

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bc_announcer.py 21 twenty-one twenty
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'concepts/stages/koh-rong/scripts'))
import announcer_say  # noqa: E402


def main(number='21', word='twenty-one', before='twenty'):
    announcer_say.main(int(number) - 1, before, 'more')
    announcer_say.main(number, word, 'last')


if __name__ == '__main__':
    main(*sys.argv[1:])
