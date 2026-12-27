import { fillClipped } from './motion.js';

// how either end of a wisp comes apart, from its last dot inward
const ENDS = [1, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0];
// how much of a wave it goes through from one end to the other, so that it is never level and never a ruled bow
const WAVE = 4.4;
// between these shares of it a near one is two pixels deep
const DEEP = [0.36, 0.64];

const isWhole = (i, { length }) => ENDS[Math.min(i, length - 1 - i)] !== 0;

const rowOf = (i, { length, bend, phase }) =>
  Math.round(bend * Math.sin(phase + (WAVE * i) / length));

function addPixel(runs, { x, y, tone }) {
  const last = runs[runs.length - 1];
  if (last && last.x + last.width === x && last.y === y && last.tone === tone) {
    last.width++;
  } else {
    runs.push({ x, y, tone, width: 1, height: 1 });
  }
}

// a wisp of blown sand as level runs of whole pixels, curved from end to end, swelling to two rows in its middle where
// it is near (`isDeep`); its middle is of the first tone, its ends and its underside of the second
export function wispRuns(wisp) {
  const { x, y, length, isDeep } = wisp;
  const [over, under] = [[], []];
  for (let i = 0; i < length; i++) {
    if (isWhole(i, wisp)) {
      const share = i / length;
      const isMiddle = share > DEEP[0] && share < DEEP[1];
      const row = y + rowOf(i, wisp);
      const isBody = share > 0.2 && share < 0.8;
      addPixel(over, { x: x + i, y: row, tone: isBody ? 0 : 1 });
      if (isDeep && isMiddle) {
        addPixel(under, { x: x + i, y: row + 1, tone: 1 });
      }
    }
  }

  return [...over, ...under];
}

// `tones`: the wisp's own and one a step nearer to what lies behind it
export function drawWindWisp(painter, wisp, tones) {
  for (const { tone, ...run } of wispRuns(wisp)) {
    painter.use(tones[tone]);
    fillClipped(painter, run);
  }
}
