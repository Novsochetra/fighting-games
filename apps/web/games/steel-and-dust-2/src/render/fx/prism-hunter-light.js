import { FX_SPRITES } from '../../data/fx-sprites.js';
import { drawFxFrame } from './fx-sheets.js';
import { drawRun } from './prism-hunter-runs.js';

const SOON = 0.72;
// the strips of his light: white hot and bright, torn as it comes and goes, and the thread that shows its way
const STRIPS = { white: 0, bright: 1, torn: 2, thread: 3, hot: 4 };
const SWELLS_FOR = 2;
const BURST_FRAMES = 3;
// how many pixels of its strip it runs on in a tick
const RUNS = 14;
const CREEPS = 3;
const TRAIL = 46;
// the torn strip is clear here, so what begins at it has no cut end
const GAP = 79;
const WAY = { name: 'hunterBeam', down: 'hunterBeamDown' };

export const isBright = (share, tick) => share < SOON || (tick >> 1) % 2 === 0;

const turnOf = (name, tick) => {
  const { ticks, frames } = FX_SPRITES[name];

  return Math.floor(tick / ticks) % frames;
};

export function drawTurning(painter, sheets, { name, tick, ...at }) {
  drawFxFrame(painter, sheets, { ...at, name, frame: turnOf(name, tick) });
}

export function drawThread(painter, sheets, { leg, share, tick }) {
  const isHot = share >= SOON && isBright(share, tick);
  const frame = isHot ? STRIPS.hot : STRIPS.thread;
  drawRun(painter, sheets, { ...leg, ...WAY, frame, flow: tick * CREEPS });
}

export function drawTrail(painter, sheets, { to }) {
  const leg = { from: { x: to.x, y: to.y - TRAIL }, to };
  drawRun(painter, sheets, { ...leg, ...WAY, frame: STRIPS.torn, flow: -GAP });
}

function stripOf({ stage, share, age }, tick) {
  if (stage === 'fades') {
    return share > 0.6 ? STRIPS.bright : STRIPS.torn;
  }

  if (age < SWELLS_FOR) {
    return STRIPS.torn;
  }

  return Math.floor(tick / 4) % 2 ? STRIPS.bright : STRIPS.white;
}

export function drawBeam(painter, sheets, { legs, tick, ...state }) {
  const frame = stripOf(state, tick);
  legs.forEach((leg) => drawRun(painter, sheets, { ...leg, ...WAY, frame, flow: tick * RUNS }));
}

const isSame = (one, other) => one.x === other.x && one.y === other.y;

export function drawTurns(painter, sheets, { legs, floor, tick }) {
  const corners = legs
    .slice(0, -1)
    .map(({ to }) => to)
    .filter((point) => legs.some(({ from }) => isSame(from, point)));
  corners.forEach((at) => drawTurning(painter, sheets, { ...at, name: 'hunterSplash', tick }));

  const end = legs[legs.length - 1].to;
  if (end.y === floor) {
    drawTurning(painter, sheets, { ...end, name: 'hunterScorch', tick });
  }
}

export function drawMuzzle(painter, sheets, { legs, age, tick }) {
  const { from, to } = legs[0];
  const { frames, ticks } = FX_SPRITES.hunterMuzzle;
  const burst = Math.floor(age / ticks);
  const turns = Math.floor(tick / ticks) % (frames - BURST_FRAMES);
  const frame = burst < BURST_FRAMES ? burst : BURST_FRAMES + turns;
  drawFxFrame(painter, sheets, { ...from, name: 'hunterMuzzle', frame, facing: to.x - from.x });
}

export function drawCharge(painter, sheets, { legs, share }) {
  const { frames } = FX_SPRITES.hunterCharge;
  const { from, to } = legs[0];
  const frame = Math.min(frames - 1, Math.floor(share * frames));
  drawFxFrame(painter, sheets, { ...from, name: 'hunterCharge', frame, facing: to.x - from.x });
}
