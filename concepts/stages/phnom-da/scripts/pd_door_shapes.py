"""The outlines of the parts `pd_door.py` takes the painted tower apart into, in the painting's own
pixels: the porch along its stones, so it stands before the smaller tower with no brick of the old
one round it, and the clay bowl beside it.
"""
import numpy as np
from PIL import Image, ImageDraw

PORCH = [
    (130, 1078), (130, 1040), (150, 1000), (178, 960), (178, 860), (150, 800), (145, 745), (145, 712),
    (152, 703), (172, 703), (171, 672), (181, 664), (184, 655), (185, 586), (203, 586), (205, 592),
    (209, 590), (209, 584), (213, 575), (220, 569), (226, 560), (232, 555), (250, 555), (262, 558),
    (272, 566), (285, 572), (287, 590), (284, 604), (296, 610), (301, 613), (301, 582), (304, 578),
    (322, 578), (328, 583), (328, 622), (317, 624), (317, 634), (345, 634), (351, 640), (352, 655),
    (358, 663), (361, 690), (364, 700), (366, 745), (366, 995), (352, 1000), (356, 1040), (356, 1078),
]
BOWL = [
    (339, 1046), (388, 1046), (388, 1056), (382, 1062), (386, 1078), (343, 1078), (343, 1068),
    (350, 1058), (341, 1056),
]


def cut(picture, outline, scale):
    fine = 4
    shape = Image.new('L', (picture.width * fine, picture.height * fine))
    ImageDraw.Draw(shape).polygon([(x * scale * fine, y * scale * fine) for x, y in outline], fill=255)
    inside = np.asarray(shape.resize(picture.size, Image.Resampling.BOX)) > 127
    values = np.asarray(picture).copy()
    values[~inside] = 0

    return Image.fromarray(values)
