import { RAFT_COLORS } from '../../art/lake-colors.js';
import { trait } from './ambient/motion.js';

const { foam, pale, ring, gold } = RAFT_COLORS;
// how far behind it the water is still stirred, and how far below the hull's own line
const TRAIL = 74;
const OPENS = 0.09;
const LINES = 3;
const STEP = 13;
const LAPS = 7;

// lit nearest the hull, the middle line gilded here and there by the sun
function lightOf({ line, i, age }) {
  if (line === 1 && i % 2) {
    return gold;
  }

  const near = i === 0 ? foam : pale;

  return age < 0.4 ? near : ring;
}

function drawLine(painter, { line, stern, waterline, tick, from }) {
  for (let i = 0; i * STEP < TRAIL; i++) {
    const back = 3 + i * STEP + line * 4 + (Math.floor(tick / LAPS) % 4);
    const age = back / TRAIL;
    const width = Math.round((11 - line * 2) * (1 - age) + 2 * trait(i, line));
    const right = Math.round(stern) - back;
    const left = Math.max(from, right - width);
    const isBroken = trait(i * 3 + line, 7) < age * 0.7;
    if (right > left && !isBroken) {
      const row = waterline + line * 2 + Math.round(back * OPENS * line);
      painter.use(lightOf({ line, i, age })).rect(left, row, right - left, 1);
    }
  }
}

// a raft hauled along by hand throws no froth: the water opens behind its hull in a few lines, which part, break up
// and are gone, in whole pixels of the water's own lights
export function drawRipples(painter, wake) {
  for (let line = 0; line < LINES; line++) {
    drawLine(painter, { ...wake, line });
  }
}
