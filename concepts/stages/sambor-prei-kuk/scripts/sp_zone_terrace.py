"""The Lion Terrace's own pieces (`dress/te-*.png`, `topples/sp-terrace-shore*.png`), drawn here pixel by
pixel where the shared ones do not fit its floor:

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_terrace.py [--look <folder>] [piece ...]

`te-face` the platform's face under its flags (sp_zone_terrace_face.py), `te-lion-plinth` and `-b` the
lions' pedestals (sp_zone_terrace_plinth.py), `te-joss`, `te-offering` and `te-garland-stone` what people set
before them (sp_zone_terrace_offerings.py) and `te-altar` the stone their candles burn on (sp_zone_terrace_altars.py), `te-hoist-head` the sheer legs the hoist's rope runs up to
(sp_zone_terrace_head.py), the krama tied there (sp_zone_terrace_gust.py), the raiders' shore
(sp_zone_terrace_timber.py) and what they dropped, a flag heaved by a root, shade and the stubs of a balustrade
(sp_zone_terrace_props.py), a young fig, straw and the gateway (sp_zone_terrace_bits.py), the hornbill and the dove (sp_zone_terrace_birds.py), and the crowns over the
screen's top corners (sp_zone_terrace_boughs.py).
"""
import sys

from PIL import Image

from sp_dress_kit import save
from sp_zone_terrace_altars import long_altar
from sp_zone_terrace_birds import dove, hornbill
from sp_zone_terrace_bits import gateway, seedling, straw
from sp_zone_terrace_boughs import boughs
from sp_zone_terrace_face import face
from sp_zone_terrace_gust import krama
from sp_zone_terrace_head import hoist_head
from sp_zone_terrace_offerings import garlanded, joss, offering
from sp_zone_terrace_plinth import plinth
from sp_zone_terrace_props import crowbar, heaved_flag, rope_coil, shade, stubs
from sp_zone_terrace_timber import shore_strip


def made():
    pieces = {
        'te-face': face(), 'te-lion-plinth': plinth(), 'te-lion-plinth-b': plinth('b'), 'te-hoist-head': hoist_head(),
        'te-joss': joss(), 'te-offering': offering(), 'te-garland-stone': garlanded(), 'te-altar': long_altar(),
        'te-rope-coil': rope_coil(), 'te-crowbar': crowbar(), 'te-heave': heaved_flag(),
        'te-heave-b': heaved_flag(8, flip=True), 'te-stubs': stubs(), 'te-seedling': seedling(), 'te-straw': straw(),
        'te-gateway': gateway(),
        **{f'te-shade-{width}': shade(width) for width in (16, 28, 40)},
        **{f'te-cloth-{frame}': krama(frame) for frame in range(8)},
        **{f'te-hornbill-{frame}': hornbill(frame) for frame in range(5)},
        **{f'te-dove-{frame}': dove(frame) for frame in range(4)},
    }

    return {name: Image.fromarray(values, 'RGBA') for name, values in pieces.items()}


def main():
    args = sys.argv[1:]
    look = args.pop(args.index('--look') + 1) if '--look' in args else None
    wanted = [name for name in args if name != '--look']
    shores = {f'sp-terrace-shore{end}': Image.fromarray(shore_strip(bool(end)), 'RGBA') for end in ('', '-left')}
    crowns = Image.fromarray(boughs(), 'RGBA')
    for name, image in {**made(), **shores, 'te-boughs': crowns}.items():
        if wanted and name not in wanted:
            continue

        if look:
            image.resize((image.width * 6, image.height * 6), Image.NEAREST).save(f'{look}/{name}.png')
            continue

        save(image, name, 'topples' if name in shores else '.' if name == 'te-boughs' else 'dress')
        print(name, image.size)


if __name__ == '__main__':
    main()
