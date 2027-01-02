// what goes with art that has one of its pixels to a pixel of the world is laid on that coarser grid too, or its light
// and steam would look drawn finer than it is
const kept = new Map();

const halfAt = (dy, rx, ry) => Math.round(rx * Math.sqrt(Math.max(0, 1 - (dy / (ry + 0.5)) ** 2)));

function makeRows(rx, ry, width) {
  const rows = [];
  for (let dy = -ry; dy <= ry; dy++) {
    const isHollow = width > 0 && Math.abs(dy) <= ry - width;
    const hole = isHollow ? halfAt(dy, rx - width, ry - width) : 0;
    rows.push({ dy, half: halfAt(dy, rx, ry), hole });
  }

  return rows;
}

function rowsOf(rx, ry, width) {
  const key = rx * 1e6 + ry * 1e3 + width;
  if (!kept.has(key)) {
    kept.set(key, makeRows(rx, ry, width));
  }

  return kept.get(key);
}

// an ellipse round (x, y), or with a `width` only a ring of it that wide
export function fillRound(context, { x, y, rx, ry = rx, width = 0 }) {
  const [middle, top] = [Math.round(x), Math.round(y)];
  const [wide, tall] = [Math.max(1, Math.round(rx)), Math.max(0, Math.round(ry))];
  for (const { dy, half, hole } of rowsOf(wide, tall, width)) {
    if (hole > 0) {
      context.fillRect(middle - half, top + dy, half - hole, 1);
      context.fillRect(middle + hole, top + dy, half - hole, 1);
    } else if (half > 0) {
      context.fillRect(middle - half, top + dy, half * 2, 1);
    }
  }
}

export function fillBar(context, { x, y, width, height = 1 }) {
  const [left, top] = [Math.round(x), Math.round(y)];
  const [right, bottom] = [Math.round(x + width), Math.round(y + height)];
  if (right > left && bottom > top) {
    context.fillRect(left, top, right - left, bottom - top);
  }
}

const RINGS = [
  { size: 1, alpha: 0.1 },
  { size: 0.66, alpha: 0.14 },
  { size: 0.36, alpha: 0.26 },
];

// light from a lamp in three flat steps, the innermost of its own color if it has a `core`, added to what it falls on
export function shineAt(context, { x, y, size, color, core = color, strength = 1 }) {
  RINGS.forEach((ring, i) => {
    context.fillStyle = i === RINGS.length - 1 ? core : color;
    context.globalAlpha = Math.min(1, ring.alpha * strength);
    fillRound(context, { x, y, rx: size * ring.size });
  });

  context.globalAlpha = 1;
}

export function fillBolt(context, { from, to, jags, wide, flickers, thick = 1 }) {
  let [x, y] = [Math.round(from.x), Math.round(from.y)];
  for (let i = 1; i <= jags; i++) {
    const share = i / jags;
    const aside = i === jags ? 0 : (flickers(i) - 0.5) * 2 * wide;
    const next = {
      x: Math.round(from.x + (to.x - from.x) * share + aside),
      y: Math.round(from.y + (to.y - from.y) * share),
    };
    layJag(context, { x, y, next, thick });
    [x, y] = [next.x, next.y];
  }
}

function layJag(context, { x, y, next, thick }) {
  const long = Math.max(1, Math.abs(next.x - x), Math.abs(next.y - y));
  for (let step = 0; step < long; step++) {
    const at = [x + ((next.x - x) * step) / long, y + ((next.y - y) * step) / long];
    context.fillRect(Math.round(at[0] - thick / 2 + 0.25), Math.round(at[1]), thick, 1);
  }
}
