"""Koh Ker's own breakables (jar, crate, basket, barrel, each whole and broken) on one sheet in the
game's frame order.
Writes `out/sheets/koh-ker-breakables.png`.
"""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'preah-vihear/scripts'))
import pv_cut  # noqa: E402
from pv_cut import despeckled, resized, sheet_pieces, trimmed  # noqa: E402

import kk_key  # noqa: E402
from kk_paths import SHEETS  # noqa: E402
from kk_ramps import in_ramps  # noqa: E402

pv_cut.keyed = kk_key.keyed

# frame order of the game's sheet: jar, crate, basket, barrel (each whole, then broken); a piece
# that is several shards is taken whole by its box, the others as their box's one big piece
BREAKABLES = [
    ('kk-breakables-jars', (40, 0, 290, 370), 26, False), ('kk-breakables-jars', (370, 410, 650, 768), 20, True),
    ('kk-breakables-crates', (171, 34, 456, 331), 25, False), ('kk-breakables-crates', (68, 365, 342, 661), 24, False),
    ('kk-breakables-jars', (710, 50, 970, 370), 21, False), ('kk-breakables-jars', (1050, 510, 1340, 768), 13, True),
    ('kk-breakables-crates', (590, 20, 990, 345), 21, False), ('kk-breakables-crates', (660, 400, 1180, 690), 16, False),
]

def breakables(frame=(48, 30)):
    out = Image.new('RGBA', (frame[0] * len(BREAKABLES), frame[1]))
    for i, (sheet, box, tall, shards) in enumerate(BREAKABLES):
        found = sheet_pieces(sheet, box, 14)
        piece = trimmed(kk_key.keyed(sheet, box)) if shards else max(found, key=lambda item: item[1].width * item[1].height)[1]
        scale = min(tall / piece.height, (frame[0] - 2) / piece.width)
        piece = in_ramps(trimmed(despeckled(resized(piece, scale), 3)), 0.5, 20)
        out.alpha_composite(piece, (i * frame[0] + (frame[0] - piece.width) // 2, frame[1] - 1 - piece.height))

    return out


def main():
    SHEETS.mkdir(parents=True, exist_ok=True)
    sheet = breakables()
    sheet.save(SHEETS / 'koh-ker-breakables.png')
    print(sheet.size)


if __name__ == '__main__':
    main()
