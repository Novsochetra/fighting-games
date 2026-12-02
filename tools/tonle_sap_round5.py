"""Cut the Tonle Sap round 5 Krea paintings to game size.

    python3 tools/tonle_sap_round5.py <paintings> [<out>]

reads the round 5 paintings (`scripts/batch18.json` and the jobs made again in `batch18b.json`,
made on the RunPod pod; they stay off the repository like every round's) and writes the keyed
cut-outs to concepts/stages/tonle-sap/game-size/r5/, each at the scale its final game size asks
for. The light jobs, painted on black, are only scaled: they are drawn adding
their light. `tools/tonle_sap_sprites.py` then cuts pieces and frames from these for the game.
"""
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from painting_layers import KEY, key  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'concepts/stages/tonle-sap/game-size/r5'

# 21:9 paintings came out 1600 px wide (16:9 ones 1400), so a row of four cells is 400 a cell; the
# boss's own poses are kept at the fighters' density, twice the game's pixels
KEYED_SCALES = {
    'r5-croc-poses-a': 0.96,
    'r5-croc-poses-b': 0.96,
    'r5-croc-poses-c': 0.96,
    'r5-croc-bite': 0.96,
    'r5-croc-fx': 0.5,
    'r5-pool-water': 0.315,
    'r5-lake-chop': 0.315,
    'r5-front-low': 0.315,
    'r5-market-raft-ground': 0.315,
    'r5-bow-spray': 0.1,
    'r5-wake-trail': 0.18,
    'r5-bomb-spin': 0.2,
    'r5-bomb-turn': 0.2,
    'r5-blast-smoke': 0.18,
    'r5-water-blast': 0.18,
    'r5-deck-fire': 0.25,
    'r5-deck-fire-loose': 0.25,
    'r5-scorch': 0.1,
    'r5-gyro-rotor': 0.135,
    'r5-gyro-rotor-side': 0.135,
    'r5-gyro-hit': 0.19,
    'r5-gyro-hit-match': 0.19,
    'r5-breakables-broken': 0.12,
    'r5-speedboat-sink': 0.37,
    'r5-rope-bridge': 0.1,
    'r5-lake-gate': 0.2,
    'r5-rain-splash': 0.12,
    'r5-rain-splash-key': 0.12,
    'r5-log-variants': 0.2,
}
ON_BLACK_SCALES = {
    'r5-croc-glints': 0.25,
    'r5-croc-glints-loose': 0.25,
    'r5-bomb-mark': 0.15,
    'r5-bomb-mark-glow': 0.15,
    'r5-torch-flame': 0.25,
    'r5-torch-flame-loose': 0.25,
}


def is_backdrop_pink(red, green, blue):
    # Krea paints the flat ground anywhere from true magenta to a deep pink; paint that is pink on
    # purpose (a mouth, a lotus) has far more green in it
    return red > 160 and blue > 110 and green < 0.45 * min(red, blue)


def pure_keyed(src, dst):
    image = Image.open(src).convert('RGB')
    out = image.copy()
    for x in range(image.width):
        for y in range(image.height):
            if is_backdrop_pink(*image.getpixel((x, y))):
                out.putpixel((x, y), KEY)

    out.save(dst)


def cut(paintings, out):
    out.mkdir(parents=True, exist_ok=True)
    for name, scale in KEYED_SCALES.items():
        pure = out / f'{name}.pure.png'
        pure_keyed(paintings / f'{name}.png', pure)
        key(pure, out / f'{name}.png', scale)
        pure.unlink()
        print(name, 'keyed at', scale)

    for name, scale in ON_BLACK_SCALES.items():
        image = Image.open(paintings / f'{name}.png').convert('RGB')
        size = (round(image.width * scale), round(image.height * scale))
        image.resize(size, Image.Resampling.LANCZOS).save(out / f'{name}.png')
        print(name, 'scaled at', scale)


if __name__ == '__main__':
    cut(Path(sys.argv[1]), Path(sys.argv[2]) if len(sys.argv) > 2 else OUT)
