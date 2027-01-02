"""What the Siege Brute fires, throws and breaks, as strips for the game: assets/sprites/fx/siege*.png, from ChatGPT's
chatgpt/brute-fx.png and fx-*.png. Each picture is cut out and all go through Pixelize on one sheet, with his own set of
colours; what was painted in his first inks takes the bark's first. Nothing is drawn.

    SD_CACHE=~/.cache/ta-prohm-boss PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python brute_effects.py
"""
from PIL import Image

from brute_colours import IRON, LOOKS, recoloured
from brute_poses import HERE, without_backdrop
from brute_sheet import GAME
from calm import calm, share_alone
from sd_one_sheet import pixelized

# a painted pixel is four of the picture's; `size` is how much of that a thing keeps on the road
PAINTED = 4
SMOKY = {**LOOKS['bark'], 'hide': IRON}
OLD = 'brute-fx'
# strip: painting, size, the rows it stands in (top, foot) and what each picture is hung on: [from, to, the column of it
# that stands still]; a strip in HOOKS hangs by that line of the painting, any other by its foot
STRIPS = {
    'siegeMark': ('fx-mark', 0.6, [
        (230, 363, [(at, at + 316, at + 158) for at in (35, 419, 803, 1187)]),
        (620, 811, [(at, at + 316, at + 158) for at in (35, 419, 803, 1187)]),
    ]),
    'siegeSmash': ('fx-smash', 0.75, [
        (110, 412, [(36, 494, 266), (525, 985, 752), (1011, 1506, 1252)]),
        (640, 857, [(37, 493, 265), (530, 990, 757), (1033, 1487, 1260)]),
    ]),
    'siegeFlash': ('fx-gun', 0.7, [(90, 332, [(113, 300, 297), (379, 753, 750), (819, 1106, 1103), (1170, 1472, 1469)])]),
    'siegeBullet': ('fx-gun', 0.6, [(468, 546, [(54, 369, 87), (431, 735, 464), (791, 1106, 824), (1165, 1483, 1198)])]),
    'siegeHit': ('fx-gun', 0.55, [(684, 902, [(74, 326, 200), (443, 720, 452), (819, 1100, 890), (1214, 1462, 1250)])]),
    'siegeBlast': ('fx-blast', 0.5, [
        (56, 453, [(74, 471, 272), (546, 954, 748), (1022, 1478, 1240)]),
        (548, 917, [(50, 482, 262), (537, 972, 755), (1032, 1478, 1250)]),
    ]),
    'siegeWave': ('fx-wave', 0.6, [(90, 282, [(39, 365, 220), (403, 748, 575), (786, 1132, 958), (1170, 1504, 1330)])]),
    'siegeDust': ('fx-wave', 0.65, [
        (414, 553, [(52, 242, 147), (309, 559, 434), (602, 898, 750), (942, 1204, 1073), (1258, 1491, 1375)]),
    ]),
    # hung on his own middle, which is right of all of it
    'siegeTrail': ('fx-swing', 1.05, [(30, 490, [(90, 380, 588), (420, 745, 918), (792, 1045, 1290), (1165, 1405, 1662)])]),
    'siegeVent': ('fx-swing', 0.7, [
        (570, 896, [(100, 232, 167), (350, 552, 450), (620, 890, 733), (925, 1178, 1027), (1232, 1462, 1327)]),
    ]),
    'siegeBomb': (OLD, 0.72, [(325, 472, [(140, 330, 219), (500, 690, 576), (850, 1040, 938), (1210, 1400, 1292)])]),
    'siegeSmoke': (OLD, 0.6, [(850, 990, [(90, 280, 180), (380, 665, 520), (765, 1150, 957), (1220, 1480, 1350)])]),
}
HOOKS = {'siegeTrail': 486, 'siegeFlash': 219, 'siegeBullet': 507, 'siegeHit': 792, 'siegeBomb': 405, 'siegeSmoke': 920}


def cut(painting, name, size, row):
    """each picture of a row, how large it will be, and how far its hook is from its left and its top"""
    top, foot, spans = row
    for left, right, column in spans:
        box = painting.crop((left, top, right, foot)).getbbox()
        picture = painting.crop((left + box[0], top + box[1], left + box[2], top + box[3]))
        wide, tall = (max(1, round(side * size / PAINTED)) for side in picture.size)
        across = round((column - left - box[0]) * size / PAINTED)
        down = round((HOOKS[name] - top - box[1]) * size / PAINTED) if name in HOOKS else tall - 1
        yield picture, (wide, tall), (across, down)


def strip(name, pictures, hooks):
    ahead = max(x for x, _ in hooks), max(y for _, y in hooks)
    wide = ahead[0] + max(picture.width - x for picture, (x, _) in zip(pictures, hooks))
    tall = ahead[1] + max(picture.height - y for picture, (_, y) in zip(pictures, hooks))
    out = Image.new('RGBA', (wide * len(pictures), tall))
    for at, (picture, (x, y)) in enumerate(zip(pictures, hooks)):
        out.alpha_composite(picture, (at * wide + ahead[0] - x, ahead[1] - y))
    out.save(GAME / f'sprites/fx/{name}.png', optimize=True)
    told = f'frameWidth: {wide}, frameHeight: {tall}, frames: {len(pictures)}, anchorX: {ahead[0]}, anchorY: {ahead[1]}'
    print(f'{name}: {{ {told} }},', 'lone %.0f%%' % (100 * share_alone(out)))


if __name__ == '__main__':
    paintings = {name: without_backdrop(Image.open(HERE / f'chatgpt/{name}.png')) for name, *_ in STRIPS.values()}
    parts, owners, hooks = [], [], []
    for name, (painting, size, rows) in STRIPS.items():
        for row in rows:
            for picture, across, hook in cut(paintings[painting], name, size, row):
                parts.append((recoloured(picture, SMOKY) if painting == OLD else picture, across))
                owners.append(name)
                hooks.append(hook)
    done = [calm(raw) for raw in pixelized('brute-effects', parts, HERE / 'palettes/brute-bark.hex', agent='Ta Prohm boss')]
    for name in STRIPS:
        mine = [at for at, owner in enumerate(owners) if owner == name]
        strip(name, [done[at] for at in mine], [hooks[at] for at in mine])
