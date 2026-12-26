"""The announcer's calls for Neak Pean as mission 25, by Koh Rong's `announcer_say.py`, and mission 24's
clear call said without "All clear!". They wait in ../audio/ until missions 21 to 24 are merged.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 np_announcer.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'concepts/stages/koh-rong/scripts'))
import announcer_say  # noqa: E402

CALLS = Path(__file__).resolve().parent.parent / 'audio'


def main():
    CALLS.mkdir(exist_ok=True)
    announcer_say.OUT = CALLS
    announcer_say.main(24, 'twenty-four', 'more')
    announcer_say.main(25, 'twenty-five', 'last')


if __name__ == '__main__':
    main()
