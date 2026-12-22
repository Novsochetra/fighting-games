"""What stands in the old canal beyond the ferry's lane, close by, and how the water shows it, each with its name
in the game."""
from PIL import Image

from pd_art import BACKDROPS, GAME, graded
from pd_zone_canal_cormorant import cormorant
from pd_zone_canal_currents import WASH_FRAMES, gate_wash, silt_run
from pd_zone_canal_drying import drying
from pd_zone_canal_fig import GIVES, fig
from pd_zone_canal_flotsam import THINGS, afloat
from pd_zone_canal_gate import gate
from pd_zone_canal_gate_bricks import LINE as GATE_LINE
from pd_zone_canal_jetty import LINE as JETTY_LINE
from pd_zone_canal_jetty import jetty
from pd_zone_canal_levee import cart_wheel
from pd_zone_canal_mirror import STRAW_ROWS, on_the_water, straw_on_water
from pd_zone_canal_piles import LINE as PILE_LINE
from pd_zone_canal_piles import TIED, piles
from pd_zone_canal_snag import LINE as SNAG_LINE
from pd_zone_canal_snag import snag
from pd_zone_canal_stub import LINE as STUB_LINE
from pd_zone_canal_stub import stub


def stage(name):
    """A landing as it stands, without the frames beside it."""
    whole = Image.open(GAME / f'sprites/lake/{name}-lashed.png').convert('RGBA')

    return whole.crop((0, 0, min(whole.width, 128), whole.height))


# whose picture lies on the near water, the row of its own water in it, and that row in the world
MIRRORED = {
    'gate': (gate, GATE_LINE, 188),
    'snag': (snag, SNAG_LINE, 186),
    'stub': (stub, STUB_LINE, 187),
    'jetty': (jetty, JETTY_LINE, 187),
    'stage-near': (lambda: stage('pd-stage-near'), PILE_LINE, 204),
    'stage-far': (lambda: stage('pd-stage-far'), PILE_LINE, 204),
}


def burning_low(frame):
    """The first stage's lantern once more over the last boards, its wick turned down: the ferry's is the light here."""
    return graded(Image.open(BACKDROPS / f'fx/canal-stage-lamp-{frame}.png').convert('RGBA'), (0.92, 0.78, 0.6), 0.86)


def in_front(picture):
    """What lies nearer the eye than the hulls is darker than they are."""
    return graded(picture, (0.6, 0.66, 0.68), 0.8)


def mirrored(name, frame):
    draw, line, stands = MIRRORED[name]

    return on_the_water(draw(), line, stands, frame)


IN_THE_LANE = {
    'dress/canal-gate': gate,
    'dress/canal-snag': snag,
    **{f'dress/canal-cormorant-{frame}': lambda frame=frame: cormorant(frame) for frame in range(5)},
    **{f'dress/canal-drying-{frame}': lambda frame=frame: drying(frame) for frame in range(5)},
    'dress/canal-cart-wheel': cart_wheel,
    'dress/canal-jetty': jetty,
    'dress/canal-stub': stub,
    **{f'fx/canal-stub-lamp-{frame}': lambda frame=frame: burning_low(frame) for frame in range(3)},
    **{f'dress/canal-fig-{frame}': lambda frame=frame: fig(frame) for frame in range(len(GIVES))},
    **{f'fx/canal-{which}-{frame}': lambda which=which, frame=frame: in_front(afloat(which, frame))
       for which in THINGS for frame in range(4)},
    **{f'fx/canal-piles-{name}-{frame}': lambda name=name, frame=frame: piles(name, frame)
       for name in TIED for frame in range(4)},
    **{f'dress/canal-silt-run-{frame}': lambda frame=frame: silt_run(frame) for frame in range(4)},
    **{f'dress/canal-gate-wash-{frame}': lambda frame=frame: gate_wash(frame) for frame in range(WASH_FRAMES)},
    **{f'fx/canal-mirror-{name}-{frame}': lambda name=name, frame=frame: mirrored(name, frame)
       for name in MIRRORED for frame in range(4)},
    **{f'fx/canal-straw-{which}-{frame}': lambda which=which, frame=frame: straw_on_water(which, frame)
       for which in STRAW_ROWS for frame in range(4)},
}
