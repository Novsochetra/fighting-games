"""Cut the Koh Rong Krea paintings to Steel & Dust's sizes.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 export_game.py [part ...]

reads the paintings from ~/ComfyUI-Shared/output/koh-rong (they stay off the repository) and writes,
under assets/backdrops/koh-rong/: the sky plates, each zone's far, middle, near and front layers,
the sea strips, a tile kit atlas a zone, the covers, tells, dressing and decks, the effects and the
rides; and assets/sprites/lake/koh-rong-breakables.png. Parts: backdrops, tiles, props, fx, rides.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kr_cut import GAME, OUT, save  # noqa: E402

NOTES = []
# pieces painted with their own sand under them need no shadow of ours
SANDED = ('beach-',)


def write_backdrops():
    import kr_layers
    import kr_sea
    import kr_skies

    for table in (kr_skies.skies(), kr_skies.fars(), kr_layers.layers()):
        for name, image in table.items():
            save(image, OUT / f'{name}.png', NOTES)

    for name, image in kr_sea.seas().items():
        save(image, OUT / f'fx/{name}.png', NOTES)


def write_tiles():
    import kr_kits

    for name, atlas in kr_kits.kits().items():
        save(atlas, OUT / f'kit-{name}.png', NOTES)


def write_props():
    import kr_decks
    import kr_dress
    import kr_props

    for name, image in {**kr_props.covers(), **kr_props.tells(), **kr_props.set_pieces(), **kr_props.ship(), **kr_props.boulders(), **kr_props.sprung(), **kr_props.waterfall()}.items():
        save(kr_decks.shadowed(image) if name.startswith(('hide-', 'set-')) else image, OUT / f'dress/{name}.png', NOTES)

    import kr_bare

    # the covers once their raider has leapt and thrown off their loose part (round 7)
    shown = {name: kr_decks.shadowed(image) for name, image in kr_props.covers().items()}
    for name, image in kr_bare.bare(shown).items():
        save(image, OUT / f'dress/{name}.png', NOTES)

    pieces, lit = kr_dress.pieces()
    for name, image in pieces.items():
        save(image if name.startswith(SANDED) else kr_decks.shadowed(image), OUT / f'dress/{name}.png', NOTES)
    NOTES.append(f'flames: {lit}')

    import kr_gully

    # the tidepool gully's pool, side slope and back bank, drawn at the game's pixel
    for name, image in kr_gully.gully().items():
        save(image, OUT / f'{name}.png', NOTES)

    import kr_bits

    # the village's sea rocks and roof posts, the grotto's foot, the lift lantern's wash
    for name, image in kr_bits.bits().items():
        save(image, OUT / f'{name}.png', NOTES)

    for name, (image, walk) in kr_decks.decks().items():
        save(image, OUT / f'decks/{name}.png', NOTES)
        NOTES.append(f'   walk row {walk}')

    save(kr_props.breakables(), GAME / 'assets/sprites/lake/koh-rong-breakables.png', NOTES)


def write_fx():
    import kr_fx

    for name, image in kr_fx.fx().items():
        save(image, OUT / f'fx/{name}.png', NOTES)


def write_rides():
    import kr_decks
    import kr_rides

    for name, image in kr_rides.rides().items():
        # the skirt hangs in the air under the Hill: no foot shadow
        shadow = name.startswith('dress/') and not name.startswith('dress/skirt')
        save(kr_decks.shadowed(image) if shadow else image, OUT / f'{name}.png', NOTES)


WRITERS = {'backdrops': write_backdrops, 'tiles': write_tiles, 'props': write_props, 'fx': write_fx, 'rides': write_rides}

if __name__ == '__main__':
    for part in sys.argv[1:] or list(WRITERS):
        WRITERS[part]()

    print('\n'.join(['', *NOTES]))
