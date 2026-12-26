"""What a raider hides behind, what breaks, what falls and what the flood carries."""
import numpy as np
from PIL import Image

from pd_dress_water_alight import afloat
from pd_dress_water_finish import despeckled, few, no_pink, outlined, split_toned
from pd_dress_water_motion import shadowed, swung
from pd_dress_water_paint import VILLAGE_AIR, fields, is_sack, is_teal, ramped, village
from pd_dress_water_tools import cut
from pd_wares_by_hand import whole_and_broken

EARTH, SHADE = (22, 28, 20), (16, 22, 28)


def sacking(piece):
    return ramped(piece, 'sack', only=is_sack)


def covers():
    rick = outlined(fields(cut('hide-fields-r2b', 0, 50, 24)), but=lambda pixels: pixels[..., 3] > 0)

    return {'hide-rick': shadowed(despeckled(no_pink(rick)), EARTH)}


def on_frame(pieces, size, foot):
    """A sheet of frames, each piece centred and standing on row `foot`."""
    width, height = size
    sheet = Image.new('RGBA', (width * len(pieces), height))
    for i, piece in enumerate(pieces):
        sheet.alpha_composite(piece, (i * width + (width - piece.width) // 2, foot + 1 - piece.height))

    return sheet


def heaped(size, parts):
    """Broken bits laid one over the other: (piece, x, foot)."""
    canvas = Image.new('RGBA', size)
    for piece, x, foot in parts:
        canvas.alpha_composite(piece, (x, foot - piece.height))

    return canvas


def shorter(piece, top, foot):
    """The piece with its middle taken out: its own torn top over its own foot."""
    canvas = Image.new('RGBA', (piece.width, top + foot))
    canvas.paste(piece.crop((0, 0, piece.width, top)), (0, 0))
    canvas.paste(piece.crop((0, piece.height - foot, piece.width, piece.height)), (0, top))

    return canvas


def broken_crate():
    """Its boards torn off at half their height, the temple's bronze bowls out on the ground."""
    stub = outlined(shorter(cut('breakables-crates-r2b', 4, 27), 9, 6))
    bowl, upside = [outlined(cut('breakables-crates-r2', number, 17)) for number in (4, 5)]

    return heaped((40, stub.height), [(stub, 6, stub.height), (upside, 23, stub.height), (bowl, 0, stub.height)])


# what is gone of the neck of the pot still on its rack, from its crop's corner
TORN = [(5, 0), (6, 0), (7, 0), (10, 0), (11, 0), (12, 0), (13, 0), (11, 1), (12, 1), (13, 1), (13, 2)]


def broken_rack(rack, shards):
    """One pot left on it with its neck off, the top rail gone, the other two in shards."""
    rail = rack.crop((0, rack.height - 6, rack.width, rack.height))
    kept = rack.crop((0, rack.height - 15, rack.width // 3 + 1, rack.height))
    for spot in TORN:
        kept.putpixel(spot, (0, 0, 0, 0))
    heap = ramped(shards, 'pot').crop((0, 2, shards.width, shards.height))

    return heaped((rack.width, 15), [(rail, 0, 15), (kept, 0, 15), (heap, rack.width - heap.width - 2, 14)])


def out_of_paintings():
    """Whole, broken: a water jar, a raiders' crate, a rack of palm-sugar pots."""
    jar = outlined(cut('breakables-jars-r2', 0, 21))
    shards = outlined(cut('breakables-jars-r2', 2, 32))
    crate = outlined(cut('breakables-crates-r2b', 0, 29))
    rack = outlined(cut('breakables-jars-r2', 1, 46))

    return [jar, shards, crate, broken_crate(), rack, broken_rack(rack, shards)]


def barricade():
    """Three states on one frame, the leaning door in the same place in each."""
    whole, damaged, heap = (few(outlined(no_pink(split_toned(sacking(cut('barricade-break', number, width, 24)), **VILLAGE_AIR))), 24)
                            for number, width in ((0, 92), (1, 69), (2, 61)))
    size = (96, 40)

    return [heaped(size, [(whole, 1, 38)]), heaped(size, [(damaged, 14, 38)]), heaped(size, [(heap, 28, 38)])]


def under_the_beam(rows, columns):
    """The rope and its jar without the bracket: right of a line that leans in from the brace's foot."""
    low, across = rows - 29, columns - 25

    return (low >= 9) & ((low >= 28) | (across > np.where(low < 13, 20, 19.5 - (low - 7) * 0.5)))


def hung_jar():
    """The huge water jar in its rope sling."""
    jar = ramped(cut('jar-drop-r2', 0, 30, keep=under_the_beam), 'dark-clay', only=is_teal)

    return {'jar-hung': swung(outlined(no_pink(split_toned(jar, **VILLAGE_AIR))), 2)}


def flotsam():
    def drift(piece, ramp=None):
        return afloat(outlined(despeckled(no_pink(fields(ramped(piece, ramp) if ramp else piece)))))

    sheet = 'flotsam'
    coconuts = heaped((22, 10), [(outlined(cut(sheet, 3, 10).crop((0, 0, 10, 8))), 0, 10), (outlined(cut(sheet, 10, 10).crop((0, 0, 10, 6))), 11, 10)])
    basket = cut(sheet, 6, 17)
    weeds = cut(sheet, 9, 26)

    return {
        'float-log': drift(cut(sheet, 0, 54), 'bark'),
        'float-bamboo': drift(cut(sheet, 5, 42).crop((0, 0, 42, 8))),
        'float-coconuts': drift(coconuts),
        'float-basket': drift(basket.crop((0, 0, basket.width, basket.height - 5)), 'straw'),
        'float-boat': drift(cut(sheet, 7, 50), 'timber'),
        'float-weeds': drift(weeds.crop((0, 0, weeds.width, weeds.height - 4))),
    }


def prop_pieces():
    cask = village(cut('breakables-boat-r2', 1, 23))

    return {
        **covers(),
        'boat-trestle': shadowed(outlined(no_pink(village(cut('breakables-boat-r2', 0, 76, 20)))), SHADE),
        'cask': shadowed(outlined(no_pink(cask)), SHADE),
        **hung_jar(),
        **flotsam(),
    }


def sprite_sheets():
    """The sheets the engine's own breakables and fence read: frames of one size. The pile of rice sacks was cut from
    `pd-breakables-crates-r2` and `pd-breakables-crates`, and its burlap mended by hand."""
    frames = [few(no_pink(split_toned(piece, **VILLAGE_AIR))) for piece in out_of_paintings()] + whole_and_broken('sacks')

    return {'breakables': on_frame(frames, (48, 30), 29), 'fence': on_frame(barricade(), (96, 42), 41)}
