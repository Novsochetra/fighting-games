"""Cut the Tonle Sap round 6 Krea paintings to game size.

    python3 tools/tonle_sap_round6.py <paintings> [<out>]

reads the round 6 paintings (`scripts/batch19.json`, and the crocodile poses made again with short
prompts, listed in `prompts-round6.md`; they stay off the repository like every round's) and writes
the keyed cut-outs to concepts/stages/tonle-sap/game-size/r6/, each at the scale its game size
asks for. The boardwalk tiles are painted edge to edge, with no ground to key, and are only scaled.
"""
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from painting_layers import key  # noqa: E402
from tonle_sap_round5 import pure_keyed  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'concepts/stages/tonle-sap/game-size/r6'

# every crocodile was painted about 1550 px long; one scale makes each 360 px from snout to tail tip,
# the fighters' density, so his poses swap frame for frame at one size
CROC = 0.232
KEYED_SCALES = {
    'r6-croc-stand': CROC,
    'r6-croc-crawl-a': CROC,
    'r6-croc-crawl-b': CROC,
    'r6-croc-tail-1': CROC,
    'r6-croc-bite-open-m-s2641': CROC,
    'r6-croc-bite-shut-m-s2641': CROC,
    'r6-croc-ko-back-s2633': CROC,
    'r6-fig-crown': 0.1875,
    'r6-speedboat-wreck': 0.092,
    'r6-gyro-hurt': 0.141,
}
SCALED = {
    'r6-boardwalk-straight': 0.105,
    'r6-boardwalk-long': 0.105,
    'r6-boardwalk-slant': 0.105,
}


def cut(paintings, out):
    out.mkdir(parents=True, exist_ok=True)
    for name, scale in KEYED_SCALES.items():
        pure = out / f'{name}.pure.png'
        pure_keyed(paintings / f'{name}.png', pure)
        key(pure, out / f'{name}.png', scale)
        pure.unlink()
        print(name, 'keyed at', scale)

    for name, scale in SCALED.items():
        image = Image.open(paintings / f'{name}.png').convert('RGB')
        size = (round(image.width * scale), round(image.height * scale))
        image.resize(size, Image.Resampling.LANCZOS).save(out / f'{name}.png')
        print(name, 'scaled at', scale)


if __name__ == '__main__':
    cut(Path(sys.argv[1]), Path(sys.argv[2]) if len(sys.argv) > 2 else OUT)
