import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_WISPS } from '../../data/ap.js';
import { clamp } from '../../lib/math.js';
import { wispAt } from '../../sim/bosses/ap-times.js';
import { inLight } from './fine-pixels.js';
import { drawGhostLight } from './ghost-glow.js';

// what a wisp leaves in the air: how many specks, how much older each is than the one before, how
// far aside the last has curled, and how fast it curls
const TAIL = { specks: 56, apart: 0.22, curl: 4, winds: 0.62 };
// up to this share of it the tail is two pixels thick, then one, and past the last it falls apart
const THICK = 0.2;
const WHOLE = 0.55;
const LOOSE = 0.78;
// three of them leave her lips as one: whole, or with their tails begun there, they would white out
// her face, `clear` of it from her lips. Each is a spark, and grows once it is past her profile
const WISP = { least: 4, wide: 11, grown: 8, faint: 0.3, clear: 24 };

const grownTo = (least, most, { time }) =>
  least + (most - least) * clamp((time - AP_WISPS.clears.ticks) / WISP.grown, 0, 1);
const isOverHer = ({ from }, { x, y }) => Math.hypot(x - from.x, y - from.y) < WISP.clear;

// a speck stays where it was left and curls aside as it ages
function speckAt(wisp, i) {
  const left = wisp.time - (i + 2) * TAIL.apart;
  const [spot, next] = [wispAt(wisp, left), wispAt(wisp, left + 0.5)];
  const [dx, dy] = [next.x - spot.x, next.y - spot.y];
  const aside = (Math.sin(left * TAIL.winds) * TAIL.curl * i) / TAIL.specks;
  const length = Math.hypot(dx, dy) || 1;

  return {
    x: Math.round(spot.x - (dy / length) * aside),
    y: Math.round(spot.y + (dx / length) * aside),
  };
}

const isGone = (share, i) => (share > WHOLE && i % 4 === 1) || (share > LOOSE && i % 4 !== 0);

function lookAt(share) {
  if (share < THICK) {
    return { color: AP_COLORS.pale, wide: 2 };
  }

  return { color: share < WHOLE ? AP_COLORS.jade : AP_COLORS.deep, wide: 1 };
}

// every pixel of it once, the newest first: laid on twice as light, it would burn a hole of white
export function tailOf(wisp) {
  const pixels = new Map();
  const count = Math.min(TAIL.specks, Math.floor(wisp.time / TAIL.apart) - 2);
  for (let i = 0; i < count; i++) {
    const share = i / TAIL.specks;
    const { x, y } = speckAt(wisp, i);
    const { color, wide } = lookAt(share);
    const hidden = isGone(share, i) || isOverHer(wisp, { x, y });
    for (let j = 0; j < wide * wide && !hidden; j++) {
      const at = { x: x + (j % wide), y: y + (j >> 1), color };
      const key = `${at.x},${at.y}`;
      pixels.set(key, pixels.get(key) ?? at);
    }
  }

  return [...pixels.values()];
}

export function drawWisp(painter, wisp) {
  const { context } = painter;
  inLight(context, () => {
    for (const { x, y, color } of tailOf(wisp)) {
      context.fillStyle = color;
      context.fillRect(x, y, 1, 1);
    }
  });

  const wide = Math.round(grownTo(WISP.least, WISP.wide, wisp));
  const alpha = grownTo(WISP.faint, 1, wisp);
  drawGhostLight(painter, { x: wisp.x, y: wisp.y, wide, alpha });
}
