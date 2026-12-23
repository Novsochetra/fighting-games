import { flicker } from '../fx/fine-pixels.js';
import { drawHairOnFloor, inside } from './hair-on-floor.js';

const FAR = 400;
// strands of so many rows each, that end so far past the edge of the stone they struck
const STRANDS = { count: 34, rows: 3, least: 1, uneven: 4 };
// what of her is never cut, however close to her the stone is
const FACE = 13;
// the pictures of her lash in which its ends have wound round the stone, and of those ends for each; in the first
// her hair is still on its way, and has only come `within` so much of her
const WOUND = {
  7: { ends: 0, within: 56 },
  8: { ends: 0, within: FAR },
  9: { ends: 1, within: FAR },
};

// the stone that stopped her hair, while she lashes: where, how high it stands and to which side of her
export function stoneOf({ x, move, ai }) {
  const stone = move?.beats === 'lash' ? ai.stone : null;

  return stone ? { ...stone, side: Math.sign(stone.at - x) || 1 } : null;
}

// what may be drawn of her: a strip for every strand, from far behind her to its own end; those over the top of
// the stone go on over it
export function strandsUpTo({ at, side, top: stoneTop }, { x, y }) {
  const { count, rows, least, uneven } = STRANDS;
  const top = Math.round(y) - (count * rows) / 2;
  const reach = Math.max(FACE, Math.abs(at - x));

  return Array.from({ length: count }, (_, i) => {
    const isOver = top + (i + 1) * rows <= stoneTop;
    const past = isOver ? FAR : least + Math.floor(flicker(i, 3) * uneven);
    const end = Math.round(x + side * (reach + past));

    return {
      left: side > 0 ? end - FAR * 2 : end,
      top: i ? top + i * rows : top - FAR,
      width: FAR * 2,
      height: i && i < count - 1 ? rows : rows + FAR,
    };
  });
}

// what is drawn of her: her hair goes no further than the stone that stops it, as the blow does, and
// ends on the floor
export function drawHair(painter, options, draw) {
  const { fighter } = options;
  const stone = stoneOf(fighter);
  drawHairOnFloor(painter, options, () => {
    if (stone) {
      inside(painter.context, strandsUpTo(stone, fighter), draw);
    } else {
      draw();
    }
  });
}

// where it struck, the ends of it wind round the edge: a picture hung by that edge, clear of her face, and none of
// it where there is no stone
export function drawWound(painter, { at, ...options }, draw) {
  const { fighter } = options;
  const stone = stoneOf(fighter);
  const [strip, index] = at.frame;
  const wound = strip === 'hairLash' ? WOUND[index] : null;
  if (!stone || !wound || Math.abs(stone.at - fighter.x) > wound.within) {
    return;
  }

  const from = fighter.x + stone.side * FACE;
  const ahead = { left: stone.side > 0 ? from : from - FAR, top: stone.top };
  drawHairOnFloor(painter, options, () =>
    inside(painter.context, [{ ...ahead, width: FAR, height: FAR }], () =>
      draw({ ...at, frame: ['wound', wound.ends], x: stone.at }),
    ),
  );
}
