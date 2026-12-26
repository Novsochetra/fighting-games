"""What the raiders let fall on the lift (`ride/np-sack`): the bucket of silt that hangs from the arm of
ChatGPT's `dredge-stage`, on as much of its own rope as reaches up out of the screen. The game shows it
whole while it hangs, without the rope as it falls, and without its sling as it lies
(`src/render/ride/ride-sack-art.js`). `rework/r-sack`, once it is painted, only has to be cut in here."""
from PIL import Image

from np_art import MISSION, graded, painting
from np_rides_matter import saved
from np_rides_paint import brown_lined

PICTURE_WIDE = 205
# the bucket with its sling from the knot down, and the rope over it: columns and rows of the painting
BUCKET, ROPE, ROPE_AT = (169, 47, 189, 80), (176, 22, 182, 46), 7
HANGS = 120
# as dull as the lift's old bamboo
OLD_WOOD = dict(multiply=(0.84, 0.86, 0.84), saturation=0.72)


def build():
    stage = painting(str(MISSION / 'chatgpt/dredge-stage.png'), width=PICTURE_WIDE)
    bucket, rope = stage.crop(BUCKET), stage.crop(ROPE)
    out = Image.new('RGBA', (bucket.width, HANGS + bucket.height))
    for row in range(HANGS - rope.height, -rope.height, -rope.height):
        out.paste(rope, (ROPE_AT, row))

    out.alpha_composite(bucket, (0, HANGS))
    saved(graded(brown_lined(out), **OLD_WOOD), 'np-sack', 24)
