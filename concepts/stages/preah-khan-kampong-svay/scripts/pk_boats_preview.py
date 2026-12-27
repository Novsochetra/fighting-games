"""Moving previews and contact sheets of the rides, from the finished sheets themselves, into ../sheets/.
The numbers are those of ../build/boats-art.md; the ground under them moves by the way gone.
"""
from PIL import Image

from pk_boats_lib import BOATS, GAME, STAGE

SHEETS = STAGE / 'sheets'
SKY, BED, MARK = (206, 170, 108), (178, 158, 122), (120, 104, 84)
BULL = {
    'elephant': (196, 6, -14),
    'elephant-head': (136, -132, -12),
    'elephant-deck': (212, 2, 40),
}


def sheet(name):
    return Image.open(BOATS / f'{name}.png').convert('RGBA')


def frame_of(picture, width, index):
    return picture.crop((index * width, 0, (index + 1) * width, picture.height))


def scene(width, height, line, way):
    """Flat sky and bed, with marks on the bed every 32 px that go by as he walks."""
    out = Image.new('RGBA', (width, height), (*SKY, 255))
    out.paste((*BED, 255), (0, line, width, height))
    for x in range(-32, width + 32, 32):
        left = x - way % 32
        out.paste((*MARK, 255), (left, line, left + 6, line + 3))
        out.paste((*MARK, 255), (left + 15, line + 8, left + 25, line + 10))

    return out


def bull(way_px, clock, raised=None, walking=True, size=(300, 230), deck=(50, 64)):
    """`deck` is where the deck's left end meets the walk line."""
    out = scene(*size, deck[1] + 132, way_px)
    step = way_px // 4 % 20
    frames = {
        'elephant': step if walking else 20 + clock // 10 % 8,
        'elephant-head': raised if raised is not None else (step if walking else clock // 7 % 20),
        'elephant-deck': clock // 5 % 8 if not walking else 0,
    }
    for name in ('elephant', 'elephant-head', 'elephant-deck'):
        width, left, top = BULL[name]
        out.alpha_composite(frame_of(sheet(name), width, frames[name]), (deck[0] - left, deck[1] - top))

    return out


def gif(name, frames, ticks, scale=2):
    big = [frame.convert('RGB').resize((frame.width * scale, frame.height * scale), 0) for frame in frames]
    palette = big[0].quantize(128, method=Image.Quantize.MEDIANCUT, dither=0)
    flat = [frame.quantize(palette=palette, dither=0) for frame in big]
    flat[0].save(SHEETS / f'{name}.gif', save_all=True, append_images=flat[1:], duration=round(ticks * 1000 / 60), loop=0)


def contact(name, frames, columns, scale=1):
    width, height = frames[0].size
    out = Image.new('RGB', (width * columns, height * -(-len(frames) // columns)))
    for i, frame in enumerate(frames):
        out.paste(frame.convert('RGB'), (i % columns * width, i // columns * height))
    out.resize((out.width * scale, out.height * scale), 0).save(SHEETS / f'{name}.png')


def cart(way_px, size=(300, 230), deck=(40, 58)):
    out = scene(*size, deck[1] + 144, way_px)
    out.alpha_composite(frame_of(sheet('ox-cart'), 230, way_px // 6 % 16), (deck[0] - 12, deck[1] - 14))

    return out


def going_over(tick, size=(420, 240), deck=(40, 72)):
    """The cart left behind: it falls to pieces, five ticks a frame, and its ox runs out of the picture."""
    out = scene(*size, deck[1] + 144, 0)
    fled = 2.4 * (tick * tick / 16 if tick < 8 else tick - 4)
    ox = frame_of(sheet('ox-free'), 120, int(fled / 3) % 16)
    out.paste(ox, (deck[0] + 98 + round(fled * 2), deck[1] + 64), ox)
    out.alpha_composite(frame_of(sheet('ox-cart-wreck'), 230, min(6, tick // 5)), (deck[0] - 12, deck[1] - 28))

    return out


def convoy(way_px):
    """The bull with a cart alongside from behind, both on one ground, as in a wave of the ride."""
    out = scene(480, 240, 72 + 132, way_px)
    out.alpha_composite(frame_of(sheet('ox-cart'), 230, way_px // 6 % 16), (170 - 152 + 32 - 12, 60 - 14))
    for name in ('elephant', 'elephant-head', 'elephant-deck'):
        width, left, top = BULL[name]
        frame = 0 if name == 'elephant-deck' else way_px // 4 % 20
        out.alpha_composite(frame_of(sheet(name), width, frame), (170 - left, 72 - top))

    return out


def crossing():
    """The raft between its posts."""
    out = Image.new('RGBA', (300, 100), (120, 152, 146, 255))
    lake = GAME / 'assets/sprites/lake'
    raft = frame_of(sheet('rope-raft-swing'), 116, 0)
    out.alpha_composite(raft, (70, 50))
    for name, width, x in (('near', 33, 20), ('far', 36, 220)):
        post = frame_of(Image.open(lake / f'pk-ferry-post-{name}.png').convert('RGBA'), width, 0)
        out.alpha_composite(post, (x, 79 - post.height))

    return out


def main():
    walk = [bull(4 * i, i * 3) for i in range(20)]
    contact('boats-elephant-walk', walk, 5)
    gif('boats-elephant-walk', walk, 3.3)
    call = [bull(0, 5 * i, raised=20 + min(i, 7, max(0, 21 - i)), walking=False, size=(320, 230)) for i in range(22)]
    contact('boats-elephant-call', call[:10], 5)
    gif('boats-elephant-call', call, 5)
    gif('boats-elephant-stand', [bull(0, 5 * i, walking=False) for i in range(28)], 5)
    trot = [cart(6 * i) for i in range(16)]
    contact('boats-ox-cart', trot, 4)
    gif('boats-ox-cart', trot, 3)
    falls = [going_over(5 * i) for i in range(20)]
    contact('boats-cart-falls', falls[:9], 3)
    gif('boats-cart-falls', falls, 5)
    gif('boats-convoy', [convoy(4 * i) for i in range(120)], 3.3)
    contact('boats-convoy', [convoy(48)], 1, 3)
    contact('boats-raft', [crossing()], 1, 4)


if __name__ == '__main__':
    main()
