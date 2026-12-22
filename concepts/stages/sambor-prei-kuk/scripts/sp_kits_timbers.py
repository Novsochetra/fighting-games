"""Old timbers left in the dig's undersides, drawn pixel by pixel: the cut ends of props and beams standing out
of the earth, and planks broken off and hanging at a slant. Lit on the left, a dark line round them.
"""
import numpy as np

WIDE = 17
OUTLINE = (24, 28, 36)


def post(rows, wood, random):
    """A prop sawn off under the ceiling: a timber `wide` pixels across, its sawn end pale under it."""
    light, body, dark, shade = wood
    wide = int(random.integers(4, 7))
    tall = int(np.clip(rows, 6, random.integers(11, 21)))
    out = np.zeros((tall + 1, WIDE, 4))
    left = (WIDE - wide) // 2 + int(random.integers(-2, 3))
    for x in range(wide):
        tone = light if x == 0 else shade if x == wide - 1 else dark if x == wide - 2 else body
        out[:tall, left + x] = [*tone, 255]

    for y in range(2, tall - 2, int(random.integers(3, 6))):
        out[y, left + 1 + int(random.integers(0, max(1, wide - 2)))] = [*dark, 255]

    out[tall - 1, left:left + wide] = [*light, 255]
    out[tall, left:left + wide] = [*OUTLINE, 255]
    out[:tall + 1, left - 1] = [*OUTLINE, 255]
    out[:tall + 1, left + wide] = [*OUTLINE, 255]

    return out


def plank(rows, wood, random):
    """A board broken off one end and hanging from the other at a slant, its broken end splintered."""
    light, body, dark, shade = wood
    tall = int(np.clip(rows, 8, random.integers(10, 22)))
    out = np.zeros((tall + 2, WIDE, 4))
    lean = random.choice((-1, 1)) * random.uniform(0.25, 0.5)
    for y in range(tall):
        x = int(round(WIDE // 2 + lean * (y - tall / 2)))
        for step, tone in enumerate((OUTLINE, light, body, shade, OUTLINE)):
            out[y, np.clip(x - 2 + step, 0, WIDE - 1)] = [*tone, 255]

    tip = int(round(WIDE // 2 + lean * (tall / 2)))
    out[tall, np.clip([tip - 1, tip + 1], 0, WIDE - 1)] = [*dark, 255]
    out[tall + 1, np.clip(tip + int(random.choice((-1, 1))), 0, WIDE - 1)] = [*OUTLINE, 255]

    return out


def timbers(spec, random):
    """`spec['timbers']`: (posts, planks), in the wood's light, body, dark and shade."""
    posts, planks = spec.get('timbers', (0, 0))
    wood = spec.get('wood')

    return [post(30, wood, random) for _ in range(posts)] + [plank(30, wood, random) for _ in range(planks)]
