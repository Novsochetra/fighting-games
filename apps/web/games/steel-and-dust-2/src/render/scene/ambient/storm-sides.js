import { VIEW_WIDTH } from '../../../config.js';
import { STORM_FALL } from '../../../sim/bosses/storm-front.js';
import { drawStormBank } from './storm-bank.js';
import { drawStormBursts } from './storm-bursts.js';
import { drawStormEyes } from './storm-eyes.js';
import { drawStormTongue } from './storm-tongue.js';

// an end's front is drawn as if it came in from the right, the whole picture turned round for the
// left end, which is a storm of its own
function drawSide(painter, tide, { side, width }) {
  const { context } = painter;
  const mirrored = side === 'left';

  context.save();
  context.translate(mirrored ? VIEW_WIDTH : 0, 0);
  context.scale(mirrored ? -1 : 1, 1);
  const front = Math.round(VIEW_WIDTH - width);
  drawStormBank(painter, { ...tide, front, bank: `storm-${side}` });
  if (!tide.gone) {
    drawStormBursts(painter, { ...tide, front, side });
  }

  context.restore();
}

function drawSides(painter, tide, storm) {
  for (const side of ['left', 'right']) {
    if (storm[side] > 0) {
      drawSide(painter, tide, { side, width: storm[side] });
    }
  }
}

// each floor as [the screen's column it begins on, the row of its slabs' upper edge], the camera being locked in his fight
function standBehind(context, floors) {
  context.beginPath();
  floors.forEach(([from, row], i) => {
    const to = floors[i + 1]?.[0] ?? VIEW_WIDTH;
    context.rect(from, 0, to - from, row);
  });
  context.clip();
}

// a boss's dust front (`fogTide` with `storm`) stands as wide at either end as the sim says; beaten, he
// lets the wind go and it tears the dust away with it. On a road that names its `floors` it stands behind their slabs
export function drawStormSides(painter, tide) {
  const { game, effect } = tide;
  if (!game) {
    return;
  }

  const { context } = painter;
  context.save();
  if (effect.floors) {
    standBehind(context, effect.floors);
  }

  if (game.storm) {
    drawSides(painter, { ...tide, gone: (game.storm.fallen ?? 0) / STORM_FALL }, game.storm);
  }

  drawStormTongue(painter, tide);
  drawStormEyes(painter, tide);
  context.restore();
}
