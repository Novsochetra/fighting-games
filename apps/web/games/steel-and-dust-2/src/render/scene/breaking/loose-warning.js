import { STONE_BREAK_COLORS } from '../../../art/lake-colors.js';
import { blockWarning } from '../../../sim/hazards/falling-blocks.js';
import { drawGrit } from './stone-warning.js';

// grit runs out of the joint on either side of it from the first tick, and out of its crack once it is about to go
const JOINTS = [
  { aside: -13, from: 0 },
  { aside: 13, from: 0 },
  { aside: -2, from: 0.5 },
];
const STREAM = { width: 7, least: 0.5 };
// how far its shade reaches to each side on the floor's rows, and how much further in its darker middle begins
const REACH = [10, 15, 13, 8];
const PENUMBRA = 4;
// how strong each of the two is as it first shivers, and what the time till it goes adds
const [FAINT, GATHERS] = [0.2, 0.3];

function drawGritOut(context, { block, terrain, progress }) {
  for (const { aside, from } of JOINTS.filter((joint) => joint.from <= progress)) {
    drawGrit(context, {
      plank: { x: block.x + aside, y: block.ceiling, time: block.time },
      ...{ width: STREAM.width, terrain, depth: 0, grit: STONE_BREAK_COLORS.grit },
      progress: Math.max(STREAM.least, progress - from),
    });
  }
}

// one path for all of its rows: a shaken picture lies between the screen's pixels, and rows filled one by one would show
// a seam there
function fillShade(context, { x, floor, share, inward }) {
  context.beginPath();
  REACH.forEach((most, row) => {
    const reach = Math.round(most * share) - inward;
    if (reach > 0) {
      context.rect(x - reach, floor + row, reach * 2, 1);
    }
  });
  context.fill();
}

// the floor's own stone is seen through it, thinner at its ends, broader and darker the looser the stone is
function drawShadow(context, { x, floor, progress }) {
  const share = 0.55 + 0.45 * progress;
  context.save();
  context.globalAlpha = FAINT + GATHERS * progress;
  context.fillStyle = STONE_BREAK_COLORS.gather;
  fillShade(context, { x, floor, share, inward: 0 });
  fillShade(context, { x, floor, share, inward: PENUMBRA });
  context.restore();
}

// for a block with a `warn` of its own
export function drawLooseWarning(context, { block, terrain }) {
  const falls = block.state === 'falling';
  const progress = falls ? 1 : blockWarning(block);
  if (!falls) {
    drawGritOut(context, { block, terrain, progress });
  }

  drawShadow(context, { x: Math.round(block.x), floor: block.floor, progress });
}
