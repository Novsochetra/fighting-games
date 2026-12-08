"""Each Bokor kit's atlas at 4x beside a test strip laid from it the way the tile drawer lays a zone
(Preah Vihear's `mock_kits.py`, on these kits).

    python3 bk_mock_kits.py <out file>
"""
import sys
from pathlib import Path

import bk_cut  # noqa: F401  (puts Preah Vihear's scripts on the path)
import bk_kits
import bk_tiles
import mock_kits as pv_mock

pv_mock.tiles = bk_tiles
pv_mock.SKY = (184, 200, 196, 255)

if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.parent.mkdir(parents=True, exist_ok=True)
    pv_mock.checkpoint(bk_kits.kits()).save(out)
    print(out)
