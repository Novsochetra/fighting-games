"""The Old Canal's own layers, over pd_back_water's sky and hill: the far bank with its lamps apart so
that they can be lit one by one, the silt between it and the near water, the fishers' things the
ferry passes, what stands before the eye, and the storm's front and scud.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 pd_zone_canal.py [layer ...]
"""
import sys

from PIL import Image

from pd_art import GAME, graded, home, save
from pd_back_water_kit import few_colours
from pd_painted_beasts import cat, ducklings
from pd_painted_birds import far_egret, far_swallow, storm_bird
from pd_zone_canal_adrift import basket, coconuts, jar
from pd_zone_canal_bank import LAMPS, bank_sway, bank_with, hill_nearer
from pd_zone_canal_beasts import duck, snake
from pd_zone_canal_front import canal_front
from pd_zone_canal_glow import column, storm_halo, streak
from pd_zone_canal_haze import windows_hazed
from pd_zone_canal_lamplight import glint, lamp_light
from pd_zone_canal_lane import IN_THE_LANE
from pd_zone_canal_near import NEAR_LAMPS, near_sway, near_with, net_strip
from pd_zone_canal_near_things import banana_sway
from pd_zone_canal_shelf import shelf
from pd_zone_canal_shores import spill_strip
from pd_zone_canal_smoke import nothing, puffs_strip
from pd_zone_canal_trickle import net_drip, trickle
from pd_zone_canal_water import gloom, gusts, ochre, scud, silt, squall
from pd_zone_canal_wet import baskets, lit_rain, pile_ring, sheen, swamped
from pd_zone_canal_torn import torn_leaf
from pd_zone_canal_wash import wash


def lights_apart(layer_with, lamps, lines):
    """{name: a strip as tall as the view with only what each lamp changes, column it starts at};
    `lines`: the row of the water under each lamp, the first for any not named."""
    dark = layer_with(())
    found = {}
    for name in lamps:
        found[name] = lamp_light(dark, layer_with((name,)), lines.get(name, lines['']))

    return found


def castaway(frame):
    """A rooster the flood has carried off on a bundle of house bamboo, crowing now and then."""
    raft, bird = (Image.open(home(f'dress/{name}.png')).convert('RGBA')
                  for name in (f'float-bamboo-{frame}', f'rooster-{frame // 2}'))
    canvas = Image.new('RGBA', (raft.width, raft.height + bird.height - 4))
    top = raft.getchannel('A').getbbox()[1]
    canvas.alpha_composite(raft, (0, canvas.height - raft.height))
    canvas.alpha_composite(bird.crop((0, 0, bird.width, bird.height - 2)),
                           (13, canvas.height - raft.height + top - bird.height + 4))

    return before_the_ferry(canvas)


def before_the_ferry(picture):
    """What drifts by nearest the eye, under the hull: near enough to a silhouette never to read as one of
    those who fight over it."""
    return graded(picture, (0.56, 0.6, 0.62), 0.72)


def egret(frame):
    """One wing beat of the crossings' egret, for the flocks the scene's air flies over the canal."""
    flock = Image.open(GAME / 'sprites/lake/pd-egret.png').convert('RGBA')

    return flock.crop((frame * 23, 0, frame * 23 + 23, 22))


def bank():
    return windows_hazed(few_colours(bank_with(()), 64))


def near():
    return few_colours(near_with(()), 72)


LAYERS = {
    **IN_THE_LANE,
    'canal-hill': hill_nearer,
    'canal-bank': bank,
    'canal-breach': spill_strip,
    'canal-near': near,
    'canal-net': net_strip,
    'canal-smoke': nothing,
    'canal-puffs': puffs_strip,
    'canal-banana': banana_sway,
    'canal-near-sway': lambda: few_colours(near_sway(), 40),
    'canal-bank-sway': lambda: few_colours(bank_sway(), 40),
    'canal-shelf': shelf,
    'canal-silt': lambda: silt(960),
    'canal-ochre': ochre,
    'canal-front': canal_front,
    'canal-front-reeds': lambda: canal_front(reeds=True),
    'canal-squall': squall,
    'canal-scud': scud,
    'canal-gloom': gloom,
    'canal-gusts': gusts,
    'canal-sheen': sheen,
    'fx/canal-halo-storm': storm_halo,
    'dress/canal-baskets': baskets,
    **{f'fx/canal-wash-{frame}': lambda frame=frame: wash(frame) for frame in range(6)},
    **{f'{name}-{frame}': lambda draw=draw, frame=frame: draw(frame) for frame in range(4) for name, draw in
       (('dress/canal-swamped', lambda frame: before_the_ferry(swamped(frame))), ('dress/canal-duck', duck),
        ('dress/canal-jar', jar), ('dress/canal-coconuts', coconuts), ('dress/canal-basket', basket),
        ('fx/canal-far-egret', far_egret),
        ('fx/canal-streak', streak), ('fx/canal-glint', glint), ('fx/canal-column', column),
        ('fx/canal-ring', pile_ring), ('fx/canal-lit-rain', lit_rain),
        ('fx/canal-trickle', trickle), ('fx/canal-net-drip', net_drip))},
    **{f'dress/canal-{name}-{frame}': lambda draw=draw, frame=frame: draw(frame)
       for name, draw in (('cat', cat), ('snake', snake)) for frame in range(3)},
    **{f'fx/canal-egret-{frame}': lambda frame=frame: egret(frame) for frame in range(4)},
    **{f'dress/canal-castaway-{frame}': lambda frame=frame: castaway(frame) for frame in range(4)},
    **{f'dress/canal-ducklings-{frame}': lambda frame=frame: ducklings(frame) for frame in range(4)},
    # over every zone
    **{f'fx/far-bird-{frame}': lambda frame=frame: storm_bird(frame) for frame in range(3)},
    **{f'fx/canal-swallow-{frame}': lambda frame=frame: far_swallow(frame) for frame in range(2)},
    **{f'fx/canal-leaf-{frame}': lambda frame=frame: torn_leaf(frame) for frame in range(4)},
}


def build(names):
    for name in names:
        picture = LAYERS[name]()
        print(save(picture, f'{name}.png').name, picture.size)

    for layer_with, lamps, home, lines in ((bank_with, LAMPS, 'canal-bank', {'': 164, 'jetty': 170}),
                                           (near_with, NEAR_LAMPS, 'canal-near', {'': 179})):
        if home not in names:
            continue

        for name, (picture, column) in lights_apart(layer_with, lamps, lines).items():
            print(save(picture, f'canal-lamp-{name}.png').name, picture.size, 'column', column)


if __name__ == '__main__':
    build(sys.argv[1:] or list(LAYERS))
