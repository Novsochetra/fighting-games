"""A zone's list, its crops enlarged four times and one numbered sheet of them all."""
import json

import numpy as np
from PIL import Image, ImageDraw

from pk_faults_lib import SCREEN

ZOOM = 4
CROP = (72, 56)
TICK = (0, 255, 255)
KEPT = ('kind', 'score', 'seen', 'where', 'what', 'world', 'others', 'names')


def _window(box, size):
    """a crop round a fault, large enough to see what it stands in and never past the picture"""
    spans = []
    for low, high, least, most in ((box[0], box[2], CROP[0], size[0]), (box[1], box[3], CROP[1], size[1])):
        length = min(most, max(least, min(112, high - low + 24)))
        start = max(0, min(most - length, (low + min(high, low + length)) // 2 - length // 2))
        spans.append((start, start + length))
    return spans[0][0], spans[1][0], spans[0][1], spans[1][1]


def _ticks(draw, box, window):
    """marks at the corners, set off from the fault so it stays in sight"""
    x0, y0, x1, y1 = (ZOOM * (edge - window[i % 2]) for i, edge in enumerate(box))
    for x, across in ((x0 - 7, 1), (x1 + 6, -1)):
        for y, down in ((y0 - 7, 1), (y1 + 6, -1)):
            draw.line((x, y, x + 9 * across, y), fill=TICK)
            draw.line((x, y, x, y + 9 * down), fill=TICK)


def _crop(rgb, box):
    window = _window(box, (rgb.shape[1], rgb.shape[0]))
    part = Image.fromarray(rgb[window[1] : window[3], window[0] : window[2]].astype(np.uint8))
    part = part.resize((part.width * ZOOM, part.height * ZOOM), Image.NEAREST)
    _ticks(ImageDraw.Draw(part), box, window)
    return part


def _beside(parts):
    size = (sum(each.width + 6 for each in parts) - 6, max(each.height for each in parts))
    sheet = Image.new('RGB', size, (40, 40, 40))
    x = 0
    for part in parts:
        sheet.paste(part, (x, 0))
        x += part.width + 6
    return sheet


def _played(zone, fault):
    """the same spot on the screen a player has with it nearest the middle"""
    if not zone.screens or fault.get('screen'):
        return []
    x0, y0, x1, y1 = fault['world']
    screen = min(zone.screens, key=lambda each: abs(each['camera'] + SCREEN[0] / 2 - (x0 + x1) / 2))
    box = (x0 - screen['camera'], y0, x1 - screen['camera'], y1)
    return [_crop(screen['played'], box)] if 0 <= box[0] and box[2] <= SCREEN[0] else []


def picture_of(zone, fault):
    """the fault on its strip, a repeat with up to four of its places, and beside it as it is played"""
    places = fault.get('places', [fault['box']])[:4]
    return _beside([_crop(fault['rgb'], box) for box in places] + _played(zone, fault))


def _line(i, fault):
    x0, y0, x1, y1 = fault['world']
    spot = f'{i:2} {fault["score"]:3.0f}  {fault["kind"]:10} x {x0:5}  y {y0:4}  {x1 - x0:3} x {y1 - y0:<3}'
    others = [f'{x},{y}' for x, y in fault['others']]
    extra = [f'also at {" ".join(others[:9])}'] if others else []
    named = [f'near {", ".join(fault["names"])}'] if fault['names'] else []
    said = '; '.join([fault['what'], *extra, *named])
    return f'{spot} seen {100 * fault["seen"]:3.0f}%  on {fault["where"]}:  {said}'


def _sheet(pictures, out):
    """every crop with its number, in rows no wider than a screen"""
    wide, rows, row = 1500, [], []
    for i, picture in enumerate(pictures, 1):
        if row and sum(each.width + 10 for _, each in row) + picture.width > wide:
            rows, row = [*rows, row], []
        row.append((i, picture))
    rows.append(row)
    widths = [sum(each.width + 10 for _, each in row) for row in rows]
    heights = [max(each.height for _, each in row) + 22 for row in rows]
    sheet, y = Image.new('RGB', (max(widths), sum(heights)), (24, 24, 24)), 0
    for row, height in zip(rows, heights):
        x = 0
        for i, picture in row:
            ImageDraw.Draw(sheet).text((x + 2, y + 4), str(i), fill=(255, 255, 255))
            sheet.paste(picture, (x, y + 18))
            x += picture.width + 10
        y += height
    sheet.save(out)


def write(zone, faults, notes, out):
    """the list to read, the same for a script, a crop a fault and the sheet of them"""
    for old in (out / 'crops').glob(f'{zone.name}-[0-9][0-9]-*.png'):
        old.unlink()
    pictures = [picture_of(zone, fault) for fault in faults]
    for i, (fault, picture) in enumerate(zip(faults, pictures), 1):
        picture.save(out / 'crops' / f"{zone.name}-{i:02}-{fault['kind'].replace(' ', '-')}.png")
    head = [f'{zone.name}: {len(faults)} likely faults, the plainest first', *notes, '']
    lines = head + [_line(i, each) for i, each in enumerate(faults, 1)]
    (out / f'{zone.name}-faults.txt').write_text('\n'.join(lines) + '\n')
    kept = [{key: each[key] for key in KEPT} for each in faults]
    (out / f'{zone.name}-faults.json').write_text(json.dumps(kept, indent=1, default=float))
    if pictures:
        _sheet(pictures, out / f'{zone.name}-faults.png')
