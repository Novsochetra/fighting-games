"""The raiders' stages on the Brick Terraces: plank heads on round bamboo legs that go down into the
flood. Each leg is one pole with its nodes at uneven steps, one shade darker and never a pale bar, so
nothing on them reads as a rung."""
import numpy as np
from PIL import Image

from pd_dress_hill_decks import footed, scaffold
from pd_dress_hill_tone import toned
from pd_kit_matter import ramp
from pd_rides_hoist import HEMP

BAMBOO = ramp('#241d14', '#5a4628', '#87693a', '#b28f50', '#d9b96e', '#f2dc98', '#fff2c4')
# a round pole lit from the upper left, its edges a step darker but never black
ACROSS = (1.8, 4.2, 4.5, 3.5, 2.5, 1.0)
HEAD_ROWS = 10


def post(tall, seed):
    """One leg, `tall` rows: nodes 14 to 22 apart, the pole a little greyer toward its foot."""
    random = np.random.default_rng(seed)
    tones = np.array(ACROSS)[None] + random.normal(0, 0.12, (tall, len(ACROSS)))
    node = int(random.integers(6, 14))
    while node < tall - 3:
        tones[node, 1:] -= 1.0
        tones[node + 1, 1:4] += 0.35
        node += int(random.integers(14, 23))

    return tones


def lay(pixels, tones, left, top):
    steps = np.clip(np.round(tones).astype(int), 0, len(BAMBOO) - 1)
    spot = pixels[top:top + steps.shape[0], left:left + steps.shape[1]]
    spot[..., :3], spot[..., 3] = BAMBOO[steps[:spot.shape[0], :spot.shape[1]]], 255


def brace(pixels, start, end, seed):
    """A thinner pole from one leg to the other: three rows, lit on top, its nodes far apart."""
    random = np.random.default_rng(seed)
    (left, top), (right, foot) = start, end
    steps = max(abs(right - left), abs(foot - top))
    nodes = set(np.cumsum(random.integers(13, 21, 8)).tolist())
    for step in range(steps + 1):
        x = int(round(left + (right - left) * step / steps))
        y = int(round(top + (foot - top) * step / steps))
        darker = 1 if step in nodes else 0
        for aside, down, tone in ((0, 0, 4), (0, 1, 3), (0, 2, 1), (1, 0, 3), (1, 1, 2), (1, 2, 1)):
            if 0 <= y + down < pixels.shape[0] and 0 <= x + aside < pixels.shape[1]:
                pixels[y + down, x + aside, :3], pixels[y + down, x + aside, 3] = BAMBOO[tone - darker], 255


def lashing(pixels, left, top, wide, turns=3):
    """Hemp wound round a leg where a brace meets it, a pixel proud of it each side."""
    for turn in range(turns):
        for x in range(left - 1, left + wide + 1):
            tone = 3 if turn % 2 == 0 else 2
            tone -= 1 if x in (left - 1, left + wide) else 0
            pixels[top + turn, x, :3], pixels[top + turn, x, 3] = HEMP[tone], 255


def wetted(pixels, height):
    """Dark where the flood has been up the legs."""
    out = pixels.astype(float)
    wet = np.clip((np.arange(height) - (height - 46)) / 30, 0, 1)[:, None, None] * 0.45
    out[..., :3] += (np.array((52, 46, 34)) - out[..., :3]) * wet

    return out.round().astype(np.uint8)


def stage(width, height, seed, bays=2):
    """A plank head, two legs to the flood, a crossed pair of braces in each bay."""
    legs = np.zeros((height, width, 4), np.uint8)
    middle = HEAD_ROWS + (height - HEAD_ROWS) // bays
    joints = [HEAD_ROWS + 2] + [middle + 3 * bay for bay in range(1, bays)] + [height - 12]
    for upper, lower in zip(joints, joints[1:]):
        brace(legs, (14, upper + 3), (width - 10, lower - 4), seed + upper)
        brace(legs, (width - 10, upper + 3), (14, lower - 4), seed + lower)
    for left, own in ((8, seed), (width - 14, seed + 7)):
        lay(legs, post(height - HEAD_ROWS, own), left, HEAD_ROWS)
    for joint in joints[1:-1]:
        lashing(legs, 8, joint - 1, 6)
        lashing(legs, width - 14, joint + 4, 6, 2)
    lashing(legs, width - 14, HEAD_ROWS + 1, 6)
    picture = np.asarray(toned(Image.fromarray(legs), 'terrace')).copy()
    head = np.asarray(scaffold(width, 24))[:HEAD_ROWS + 1]
    picture[:HEAD_ROWS + 1][head[..., 3] > 0] = head[head[..., 3] > 0]

    return Image.fromarray(wetted(picture, height))


STAGES = {
    'scaffold-low': lambda: stage(50, 108, 3),
    'scaffold-high': lambda: stage(50, 140, 11),
    'scaffold-mid': lambda: footed(stage(50, 80, 5, bays=1), 'terrace'),
}
