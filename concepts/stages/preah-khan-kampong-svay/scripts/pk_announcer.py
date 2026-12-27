"""The announcer's calls for Preah Khan, mission 25 of Steel & Dust 2 and its last road in the map tour, by Koh Rong's
`announcer_say.py`. Missions 22 and 23 are no longer the last road, so theirs are said again without "All clear!".

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 pk_announcer.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'concepts/stages/koh-rong/scripts'))
import announcer_say  # noqa: E402

CALLS = ROOT / 'apps/web/games/steel-and-dust-2/assets/audio/announcer'


def main():
    announcer_say.OUT = CALLS
    announcer_say.main(22, 'twenty-two', 'more')
    announcer_say.main(23, 'twenty-three', 'more')
    announcer_say.main(25, 'twenty-five', 'last')


if __name__ == '__main__':
    main()
