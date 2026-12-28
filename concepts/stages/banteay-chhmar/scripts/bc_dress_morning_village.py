"""The village on the dike, its boats and carts, and the arches under it: the big pieces of the Dry
Baray, out of the pictures ordered from ChatGPT and the paintings.
"""
from PIL import ImageDraw

from bc_dress_morning_tools import (cut, despeckled, finished, hexed, ordered, shifted, sized,
                                    squeezed, swapped)
from bc_dress_morning_decks import upturned
from bc_layers_cuts import rick

HOUSES = 'village-houses'


def silk_sway(picture, beam, hem):
    """Four frames of hanging cloth: the hem goes a pixel or two, the beam stays."""
    frames = []
    for lean in (0, 1, 2, 1):
        rows = range(beam, hem)
        frames.append(finished(shifted(picture, rows, lambda y: round(lean * (y - beam) / (hem - beam)))))

    return frames


def village():
    silk = ordered(HOUSES, (1264, 425, 1512, 627), 48)
    silk_two = sized(cut('village-near', 1), height=46)

    return {
        'br-house': [finished(ordered(HOUSES, (30, 190, 442, 627), 112))],
        'br-house-dark': [finished(ordered(HOUSES, (496, 275, 882, 627), 92))],
        'br-granary': [finished(ordered(HOUSES, (942, 205, 1226, 627), 104))],
        'br-silk': silk_sway(silk, 9, silk.height - 6),
        'br-silk-long': silk_sway(silk_two, 4, silk_two.height - 4),
        'br-palm-tall': [finished(despeckled(ordered(HOUSES, (1872, 36, 2142, 627), 148), 30))],
        'br-palm': [finished(despeckled(ordered(HOUSES, (1872, 36, 2142, 627), 116), 30))],
        'br-palms': [finished(sized(cut('baray-mid', 1), height=132))],
        'br-rick': [finished(sized(rick(), height=78))],
        'br-shed-cart': [finished(sized(cut('village-near', 4), height=70))],
        'br-shed-drum': [finished(sized(cut('village-near', 5), height=50))],
        'br-house-thatch': [finished(sized(cut('village-near', 0), height=104))],
    }


def kitchen():
    """The kitchen shed, its stove's fire beating in three frames."""
    still = finished(ordered(HOUSES, (1545, 343, 1903, 627), 64))
    mouth = (still.width * 90 // 210, still.height - 14)
    frames = []
    for tongues in (((0, 6), (2, 4), (4, 5)), ((0, 4), (2, 7), (4, 3)), ((0, 5), (2, 5), (4, 6))):
        frame = still.copy()
        pen = ImageDraw.Draw(frame)
        for x, tall in tongues:
            left = mouth[0] + x - 1
            pen.line([(left, mouth[1] + 5), (left, mouth[1] + 6 - tall)], fill=hexed('#f08c20'), width=2)
            pen.point((left, mouth[1] + 4), fill=hexed('#ffe488'))

        frames.append(finished(frame))

    return {'br-kitchen': frames}


def boats():
    return {
        'br-boat-over': [upturned()],
        'hide-boat': [finished(squeezed(cut('hide-baray-r2', 0), 68, 36))],
        'br-hide-hay': [finished(squeezed(cut('hide-baray-r2', 1), 66, 36))],
        'br-dugout': [finished(cut('bed-near', 3))],
    }


def carts():
    return {
        'hide-cart': [finished(sized(cut('hide-baray-r2', 2), height=42))],
        'br-cart-loaded': [finished(sized(cut('cart-train', 0), height=36))],
        'br-cart-empty': [finished(sized(cut('cart-train', 1), height=34))],
    }


def shrines():
    """A spirit house of each painting, a candle's flame flickering in the second."""
    shrine = finished(sized(cut('bed-near', 5), height=48))
    frames = []
    for lean in (0, 1, 0, -1):
        frame = shrine.copy()
        pen = ImageDraw.Draw(frame)
        for x in (shrine.width // 2 - 4, shrine.width // 2 + 3):
            pen.point((x + lean, shrine.height - 31), fill=hexed('#ffd048'))
            pen.point((x, shrine.height - 30), fill=hexed('#fff0b0'))

        frames.append(finished(frame))

    return {
        'br-spirit-house': [finished(sized(cut('dress-offerings', 0), height=44))],
        'br-shrine': frames,
    }


def outback():
    """What stands about the dry bed: a stork's snag, a fishers' shelter, dry lotus, a tall basket."""
    return {
        'br-snag': [finished(cut('bed-near', 0))],
        'br-shelter': [finished(sized(cut('bed-near', 1), height=48))],
        'br-lotus-dry': [finished(sized(cut('bed-near', 2), height=38))],
        'br-basket-stack': [finished(sized(cut('bed-near', 4), height=30))],
    }


def dim_hole(picture, lit=False):
    """The order painted the insides of the arches as if on fire: a dim warm brown wall instead,
    brighter only low down where candles stand."""
    def glow(red, green, blue):
        return (red > 120) & (red > green * 1.45) & (blue < 90) & (green > 55)

    width, height = picture.size
    inside = picture.crop((width // 5, height // 3, width - width // 5, height))
    inks = ('#4a2c2c', '#5c3830', '#6c4434', '#7a5038') if not lit else ('#4e2e2c', '#6c4030', '#8a5834', '#a87438')
    out = picture.copy()
    out.paste(swapped(inside, glow, inks), (width // 5, height // 3))

    return out


def lotus_keystone(arch):
    """The face on the great keystone would be under the feet of the deck: a carved lotus instead."""
    out = arch.copy()
    pen = ImageDraw.Draw(out)
    middle, top = out.width // 2, 9
    pen.ellipse((middle - 8, top + 2, middle + 8, top + 24), fill=hexed('#8c6848'), outline=hexed('#4a3030'))
    for lean, reach, ink in ((-7, 9, '#c8a070'), (7, 9, '#b08a60'), (-4, 5, '#dcb884'), (4, 5, '#c8a070'),
                             (0, 3, '#f0d4a4')):
        foot = (middle, top + 20)
        petal = [foot, (middle + lean - 2, top + reach + 6), (middle + lean, top + reach),
                 (middle + lean + 2, top + reach + 6)]
        pen.polygon(petal, fill=hexed(ink), outline=hexed('#5a4038'))

    pen.line([(middle - 6, top + 21), (middle + 6, top + 21)], fill=hexed('#f0d4a4'))
    pen.line([(middle - 5, top + 22), (middle + 5, top + 22)], fill=hexed('#8c6848'))

    return out


def candle_frames(picture, spots):
    frames = []
    for beat in (0, 1, 2):
        frame = picture.copy()
        for i, (x, y) in enumerate(spots):
            lean = ((beat + i) % 3) - 1
            frame.putpixel((x, y), hexed('#ffb830'))
            frame.putpixel((x, y - 1), hexed('#ffd860'))
            frame.putpixel((x + lean, y - 2), hexed('#f07820'))

        frames.append(finished(frame))

    return frames


def arches():
    niche = dim_hole(ordered('laterite-arches', (1688, 120, 2172, 670), 62), lit=True)
    spots = [(round(niche.width * share), niche.height - 15) for share in (0.37, 0.465, 0.56)]

    return {
        'br-arch-culvert': [finished(dim_hole(ordered('laterite-arches', (0, 230, 642, 670), 66)))],
        'br-arch-road': [finished(lotus_keystone(dim_hole(ordered('laterite-arches', (705, 0, 1620, 670), 96))))],
        'br-arch-niche': candle_frames(niche, spots),
    }


def bank_roots():
    """The undercut bank's own underside, roots, creepers and the swallows' nest: hung from a ledge."""
    boxes = ((10, 236, 692, 645), (722, 236, 1374, 645), (1404, 236, 2160, 645))
    hung = [finished(ordered('bank-roots', box, height)) for box, height in zip(boxes, (52, 60, 46))]
    # the nest stays on the first alone: earth from beside it is laid over the other two
    for i, box in ((1, (59, 5, 78, 22)), (2, (51, 3, 68, 18))):
        patch = hung[i].crop((box[0] - 19, box[1], box[2] - 19, box[3]))
        hung[i].paste(patch, box[:2], patch)

    return {f'br-bank-{name}': [finished(picture)] for name, picture in zip(('a', 'b', 'c'), hung)}


def pieces():
    return {**village(), **kitchen(), **boats(), **carts(), **shrines(), **outback(), **arches(),
            **bank_roots()}

