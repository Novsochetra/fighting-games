"""The macaques of the Naga Stair, brought down to a hero's knee, warmer, and given their small moves."""
from pb_fit import shrunk
from pb_zone_stair_tools import FUR, blank, keep, lay, mixed, ordered, picture_of, pixels_of, ramped, trim

WIDE = 280
POSES = ('sit', 'scratch', 'eat', 'step', 'stride', 'crouch', 'leap', 'land')
EDGES = ((5, 53), (65, 113), (124, 174), (182, 244), (253, 314), (326, 381), (389, 467), (474, 533))
FRAME = (44, 30)


def warm(picture):
    """Fur turned to russet; the bare face, the hands and the banana keep their own light."""
    pixels = pixels_of(picture)
    furred = pixels_of(mixed(picture, ramped(picture, FUR, gamma=1.1), 0.8))
    bare = (pixels[..., 0] > 196) & (pixels[..., 0].astype(int) - pixels[..., 2] > 50)
    furred[bare] = pixels[bare]

    return picture_of(furred)


def poses():
    whole = ordered('macaque')
    small = shrunk(whole, width=WIDE)
    share = WIDE / whole.width
    found = {}
    for name, (left, right) in zip(POSES, EDGES):
        pose = trim(small.crop((round(left * share), 0, round(right * share), small.height)))
        frame = blank(*FRAME)
        found[name] = lay(frame, warm(pose), (FRAME[0] - pose.width) // 2, FRAME[1] - pose.height)

    return found


def moved(picture, box, by):
    """One part of the picture set a pixel or two elsewhere: a tail's tip, a busy hand."""
    left, top, right, bottom = box
    out = pixels_of(picture)
    part = out[top:bottom, left:right].copy()
    out[top:bottom, left:right] = 0
    down, across = by
    held = part[..., 3] > 0
    target = out[top + down:bottom + down, left + across:right + across]
    target[held] = part[held]

    return picture_of(out)


def main():
    found = poses()
    sit, scratch, eat = found['sit'], found['scratch'], found['eat']
    keep('st-macaque-sit', colours=14, frames=[sit, moved(sit, (8, 6, 15, 12), (-1, 0)), moved(sit, (8, 6, 15, 12), (0, -1))])
    keep('st-macaque-scratch', colours=14, frames=[scratch, moved(scratch, (15, 4, 21, 12), (1, 0))])
    keep('st-macaque-eat', colours=16, frames=[eat, moved(eat, (27, 10, 34, 20), (1, 0)), moved(eat, (8, 6, 15, 12), (0, 1))])
    keep('st-macaque-walk', colours=14, frames=[found['step'], found['land'], found['stride'], found['land']])
    keep('st-macaque-leap', colours=14, frames=[found['crouch'], found['leap'], found['land']])


if __name__ == '__main__':
    main()
