import { DARTS_AT } from '../../data/enemies/prism-hunter-places.js';
import { isFalling, isStuck, warnShare } from '../../sim/hazards/prism-hunter-dart.js';
import { DUST } from '../../sim/hazards/prism-hunter-dust.js';
import { drawFxFrame } from './fx-sheets.js';
import { drawFloorCracks } from './prism-hunter-cracks.js';
import { drawTrail, drawTurning } from './prism-hunter-light.js';

const COMES = 8;
const HILT = 16;
const isOff = (time) => (time >> 1) % 2 === 0;

// slivers of light close in on a low mirror while it hangs there: this is the one thing of his to strike
const drawMirrorSign = (painter, { x, y, time: tick }, sheets) =>
  drawTurning(painter, sheets, { name: 'hunterShine', x, y, tick });

function drawDart(painter, dart, sheets) {
  const { x, y, time } = dart;
  if (time < COMES && isOff(time)) {
    return;
  }

  if (isFalling(dart)) {
    drawTrail(painter, sheets, { to: { x, y: y - HILT } });
  }

  const sinks = isStuck(dart) ? 2 : 0;
  drawFxFrame(painter, sheets, { name: 'hunterDart', frame: 0, x, y: y + sinks });
}

function markDart(painter, dart, sheets) {
  const { x, floor, time: tick } = dart;
  if (!isStuck(dart)) {
    const { half } = DARTS_AT;
    const mark = { from: x - half, to: x + half, floor, share: warnShare(dart), tick };
    drawFloorCracks(painter, sheets, mark);
  }
}

function drawDust(painter, { x, y, direction, time, settlesAt }, sheets) {
  const isGoing = time < DUST.rises * 0.5 || time > settlesAt + DUST.settles * 0.4;
  if (!isGoing || isOff(time)) {
    drawTurning(painter, sheets, { name: 'hunterDust', x, y, facing: direction, tick: time });
  }
}

export const PRISM_HUNTER_DRAWERS = {
  hunterMirror: drawMirrorSign,
  hunterDart: drawDart,
  hunterDust: drawDust,
};

export const PRISM_HUNTER_MARKS = { hunterDart: markDart };
