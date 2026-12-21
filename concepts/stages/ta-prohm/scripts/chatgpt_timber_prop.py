"""The Tunnels' timber prop, cut from ../chatgpt/chatgpt-timber-prop.png (ChatGPT's, cleaned by Pixelize
onto its own pixels): standing under its stone, standing bare, broken into a pile, and the stone alone,
which falls and comes to rest on the pile. The picture is twice the road's size, so its pieces are
halved as the breakables are, their lines and outline kept. `python3 chatgpt_timber_prop.py`.
"""
from chatgpt_props import columns_of, halved, lightness, outlined
from chatgpt_tiles import OUT, open_picture

PIECES = ['prop-loaded', 'prop-bare', 'prop-fallen', 'prop-stone']


# where the background shows through the outline's edge the picture is a purple, which would tint it red
LINE = (18, 12, 15)


# its warm browns cool toward the Tunnels' slate, so the prop stands in the same dim light
def graded(red, green, blue):
    if red > green + 40 and blue > green + 40:
        return LINE

    return round(red * 0.95), round(green * 0.98), min(255, round(blue * 1.04))


def main():
    picture = open_picture('chatgpt-timber-prop', graded, scale=1)
    pieces = [picture.crop((left, 0, right, picture.height)) for left, right in columns_of(picture)]
    if len(pieces) != len(PIECES):
        raise SystemExit(f'found {len(pieces)} pieces, not {len(PIECES)}')

    outline = min((colour for colour in picture.get_flattened_data() if colour[3]), key=lightness)
    for name, piece in zip(PIECES, pieces):
        small = outlined(halved(piece.crop(piece.getbbox())), outline)
        small.save(OUT / f'{name}.png')
        print(name, small.size)


if __name__ == '__main__':
    main()
