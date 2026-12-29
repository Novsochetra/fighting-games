"""The announcer's calls for Phnom Banan, mission 27 of Steel & Dust 2 and its last road in the map tour, by Koh Rong's
`announcer_say.py`. Mission 26 is no longer the last road, so its clear call is said again without "All clear!".

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 pb_announcer.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'concepts/stages/koh-rong/scripts'))
import announcer_say  # noqa: E402

CALLS = ROOT / 'apps/web/games/steel-and-dust-2/assets/audio/announcer'


def main():
    announcer_say.OUT = CALLS
    announcer_say.main(26, 'twenty-six', 'more')
    announcer_say.main(27, 'twenty-seven', 'last')


if __name__ == '__main__':
    main()
