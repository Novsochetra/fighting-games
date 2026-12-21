"""The back wall of the Gallery Roof's low gallery, cut from ../chatgpt/chatgpt-gallery-wall.png: its
own broken top of whole, rounded stones, its lotus band and three doorways (ChatGPT's, made to the
game's size by `pixelize --width 213`). `python3 chatgpt_gallery_wall.py`.
"""
from chatgpt_tiles import OUT, open_picture

WIDTH = 208
# the gallery lies in the shade under the lit roofs: its stones sink toward the shade, deeper the
# further down, and only the slabs along its top keep the late sun
SHADE = (30, 42, 54)
SLABS, UNDER_SLABS = 7, 19
LIT, TOP_SHADE, FOOT_SHADE = 0.1, 0.34, 0.52


def tinted_magenta(red, green, blue):
    return red > green + 40 and blue > green + 40


def graded(red, green, blue):
    return (18, 20, 26) if tinted_magenta(red, green, blue) else (red, green, blue)


def shade_at(y, height):
    if y < SLABS:
        return LIT

    if y < UNDER_SLABS:
        return LIT + (TOP_SHADE - LIT) * (y - SLABS) / (UNDER_SLABS - SLABS)

    return TOP_SHADE + (FOOT_SHADE - TOP_SHADE) * (y - UNDER_SLABS) / (height - UNDER_SLABS)


def shaded(wall):
    out = wall.copy()
    for y in range(wall.height):
        share = shade_at(y, wall.height)
        for x in range(wall.width):
            *colour, alpha = wall.getpixel((x, y))
            if alpha:
                mixed = (round(channel + (shade - channel) * share) for channel, shade in zip(colour, SHADE))
                out.putpixel((x, y), (*mixed, 255))

    return out


def main():
    picture = open_picture('chatgpt-gallery-wall', graded, scale=1)
    wall = picture.crop(picture.getbbox())
    # its last column is only the outline's soft edge
    wall = shaded(wall.crop((0, 0, WIDTH, wall.height)))
    wall.save(OUT / 'gallery-wall.png')
    print('gallery-wall', wall.size)


if __name__ == '__main__':
    main()
