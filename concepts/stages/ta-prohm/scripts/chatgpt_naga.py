"""The Yard's naga balustrade (dress/naga-rail.png), whole from its end post to its seven heads, cut
from ../chatgpt/chatgpt-naga.png (ChatGPT's, cleaned by Pixelize onto its own pixels). The old
piece stopped in a straight cut at its left end. The picture is twice the road's size, so it is
halved as the breakables are, its lines and outline kept. `python3 chatgpt_naga.py`.
"""
from chatgpt_props import halved, lightness, outlined
from chatgpt_tiles import OUT, open_picture, without_magenta


def main():
    picture = open_picture('chatgpt-naga', without_magenta, scale=1)
    piece = picture.crop(picture.getbbox())
    outline = min((colour for colour in piece.get_flattened_data() if colour[3]), key=lightness)

    naga = outlined(halved(piece), outline)
    naga.crop(naga.getbbox()).save(OUT / 'dress/naga-rail.png')
    print('naga-rail', naga.size)


if __name__ == '__main__':
    main()
