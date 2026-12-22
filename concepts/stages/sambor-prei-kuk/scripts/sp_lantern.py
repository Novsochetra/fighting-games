"""The clay lantern that swings: on its rope, and on its pole."""
import math

import numpy as np
from PIL import Image, ImageDraw

from sp_dress_kit import grounded

EMBER, FLAME, HEART = (214, 78, 30), (255, 160, 52), (255, 242, 178)
CLAY = [(206, 134, 84), (168, 96, 62), (118, 68, 54), (70, 52, 54)]
ROPE, ROPE_SHADE = (176, 146, 94), (104, 86, 62)

LANTERN = """
....rr....
...r..r...
..r....r..
..DLLlmD..
.DLlkkmmD.
DLlkkkkmmD
LlkkkkkkmD
LlkkkkkkmD
LlkkkkkkmD
DlkkkkkkdD
DlkkkkkkdD
.DlmmmmdD.
..DmmddD..
...DDDD...
"""
# the flame in its arched mouth, leaning one way and the other: where its first row is, and its rows
FLAMES = [(5, '...f..', '..ff..', '..fwf.', '.fwhf.', '.fwhwf', '..wwf.'), (6, '..f...', '..ff..', '.fwf..', '.fwhf.', '..wwf.')]


def lantern(beat):
    colours = {'r': ROPE_SHADE, 'D': CLAY[3], 'L': CLAY[0], 'l': CLAY[1], 'm': CLAY[1], 'd': CLAY[2], 'k': (92, 46, 34), 'f': FLAME, 'w': (255, 204, 100), 'h': HEART}
    lines = LANTERN.strip('\n').split('\n')
    values = np.zeros((len(lines), len(lines[0]), 4), np.uint8)
    for y, line in enumerate(lines):
        for x, mark in enumerate(line):
            if mark != '.':
                values[y, x] = (*colours[mark], 255)

    top, *flame = FLAMES[beat % 2]
    for y, line in enumerate(flame):
        for x, mark in enumerate(line):
            if mark != '.':
                values[top + y, 2 + x] = (*colours[mark], 255)

    return Image.fromarray(values, 'RGBA')


def swinging(rope=14, width=26):
    # six beats there and back: the rope leans and the clay follows it, turned a pixel at a time
    frames = []
    for beat in range(6):
        reach = 4 * math.sin(beat / 6 * 2 * math.pi)
        body = lantern(beat)
        out = Image.new('RGBA', (width, rope + body.height))
        for y in range(rope + 1):
            x = width // 2 + round(reach * (y / rope) ** 1.2)
            out.putpixel((x, y), (*ROPE, 255))
            out.putpixel((x + 1, y), (*ROPE_SHADE, 255))

        lean = reach / 4
        for y in range(body.height):
            row = body.crop((0, y, body.width, y + 1))
            out.alpha_composite(row, (width // 2 - body.width // 2 + 1 + round(reach + lean * y / body.height * 1.6), rope + y))

        frames.append(out)

    return frames


def on_a_pole(frames, height=44):
    # a bamboo pole with an arm, the lantern under the arm's end
    out = []
    for frame in frames:
        sheet = Image.new('RGBA', (34, height))
        draw = ImageDraw.Draw(sheet)
        for x, tone in ((4, (190, 158, 96)), (5, (150, 118, 72)), (6, (92, 78, 60))):
            draw.line((x, 0, x, height - 1), fill=(*tone, 255))

        for y in range(6, height, 11):
            draw.line((4, y, 6, y), fill=(80, 68, 56, 255))

        draw.line((2, 4, 23, 4), fill=(176, 142, 88, 255))
        draw.line((2, 5, 23, 5), fill=(92, 78, 60, 255))
        draw.line((7, 11, 13, 6), fill=(120, 96, 66, 255))
        hung = frame.crop((0, 8, frame.width, frame.height))
        sheet.alpha_composite(hung, (20 - frame.width // 2, 5))
        out.append(grounded(sheet, 'no', 'pole', thick=0))

    return out
