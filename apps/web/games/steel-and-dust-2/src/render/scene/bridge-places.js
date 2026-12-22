import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { waterRowUnder } from '../../sim/hazards/bridge-planks.js';
import { plankDrop } from '../../sim/hazards/falling-planks.js';
import { drawLakeFrame } from './lake-sprites.js';

// each place of a bridge has a row of frames of its own: whole, slack, coming apart, and what is
// left hanging from the bank beside it, swinging
const FRAMES = { whole: 0, shaking: 1, falling: [2, 3, 4], left: [5, 6, 5, 7] };
const PLACE_FRAMES = 8;
const APART_TICKS = 7;
const SWING_TICKS = 14;

const isDown = (plank) => plank.state === 'falling' || plank.state === 'gone';

const frameOf = (plank, frame) => plank.place * PLACE_FRAMES + frame;

// the boards go into the water, not on down over it
function drawFallingPlace(context, sheets, { plank, name, terrain }) {
  const row = waterRowUnder(terrain, plank.x) ?? VIEW_HEIGHT;
  const step = Math.min(FRAMES.falling.length - 1, Math.floor(plank.time / APART_TICKS));
  const y = plank.y + plankDrop(plank);

  context.save();
  context.beginPath();
  context.rect(plank.x - VIEW_WIDTH / 2, 0, VIEW_WIDTH, Math.min(row, VIEW_HEIGHT));
  context.clip();
  drawLakeFrame(context, sheets, {
    name,
    frame: frameOf(plank, FRAMES.falling[step]),
    x: plank.x,
    y,
  });
  context.restore();
}

function drawLeftHanging(context, sheets, { plank, name, tick }) {
  const last = LAKE_SPRITES[name].places - 1;
  if (plank.place !== 0 && plank.place !== last) {
    return;
  }

  const frame = FRAMES.left[Math.floor(tick / SWING_TICKS) % FRAMES.left.length];
  drawLakeFrame(context, sheets, { name, frame: frameOf(plank, frame), x: plank.x, y: plank.y });
}

export function drawBridgePlace(context, sheets, { plank, name, tick, terrain }) {
  if (!isDown(plank)) {
    const x = plank.x + (plank.state === 'shaking' ? (tick >> 2) & 1 : 0);
    const frame = frameOf(plank, FRAMES[plank.state]);
    drawLakeFrame(context, sheets, { name, frame, x, y: plank.y });

    return;
  }

  drawLeftHanging(context, sheets, { plank, name, tick });
  if (plank.state === 'falling') {
    drawFallingPlace(context, sheets, { plank, name, terrain });
  }
}
