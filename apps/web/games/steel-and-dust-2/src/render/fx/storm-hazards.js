import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { DEVIL_FADE, DEVIL_GROW } from '../../sim/hazards/dust-devils.js';
import { drawFxFrame, fxFrameAt } from './fx-sheets.js';
import { drawOnFoot } from './on-foot.js';

// how far the head of a column goes ahead of its foot, in px for each px a tick it drifts
const LEANS = 7;
const GREAT_SCALE = 1.5;

export function drawThunderBolt(painter, bolt, sheets) {
  const frame = Math.floor(bolt.time / 3) % 4;
  drawFxFrame(painter, sheets, {
    name: 'zap',
    frame,
    x: bolt.x,
    y: bolt.y,
    facing: bolt.direction,
  });
}

// a strip's first frames (`rises`) raise the funnel, the next (`turns`) spin it, once round in `round` ticks, and
// the last (`goes`) blow it away
const KRUTS = { rises: 6, turns: 8, goes: 6, skirt: 9 };
const DEVIL_STRIPS = {
  tornado: { name: 'tornado', rises: 3, turns: 3, goes: 2, round: 15 },
  // Krut's are on the scene's own pixels like the lake's; `skirt`: the lowest rows of each, which lie on the floor.
  // The slender one turns faster, so that they are no pair of posts, and both end a full life on a whole turn, out of
  // which their last frames were painted
  bedDevil: { ...KRUTS, name: 'krutDustDevil', round: 56.4 },
  bedDevilB: { ...KRUTS, name: 'krutDustDevilB', round: 47 },
};

function devilFrame({ time, endAt }, { rises, turns, goes, round }) {
  if (time < DEVIL_GROW) {
    return Math.floor(time / (DEVIL_GROW / rises));
  }

  if (time < endAt) {
    return rises + (Math.floor(((time - DEVIL_GROW) / round) * turns) % turns);
  }

  const gone = Math.floor((time - endAt) / (DEVIL_FADE / goes));

  return rises + turns + Math.min(goes - 1, gone);
}

export function drawDustDevil(painter, devil, sheets, { floorAt } = {}) {
  const { name, skirt, ...steps } = DEVIL_STRIPS[devil.look ?? 'tornado'];
  const at = { name, frame: devilFrame(devil, steps), x: devil.x, y: devil.y };
  if (skirt) {
    drawOnFoot(painter, sheets, {
      ...{ ...at, foot: skirt, floorAt },
      lean: Math.round((devil.vx ?? 0) * LEANS),
    });
  } else {
    drawFxFrame(painter, sheets, at);
  }
}

// the spot is marked like every boss danger, a red bar on the ground that blinks faster as the
// lightning gathers
export function drawStrikeMark(painter, strike) {
  if (strike.time >= strike.warn) {
    return;
  }

  const fast = strike.warn - strike.time < 16;
  const lit = (strike.time >> (fast ? 1 : 2)) & 1;
  const x = strike.x - strike.half;
  painter
    .alpha(lit ? 0.95 : 0.6)
    .use(COLORS.red)
    .rect(x, strike.y - 1, strike.half * 2, 6);
  painter.use(FX_COLORS.dangerLight).rect(x, strike.y - 1, strike.half * 2, 1);
  painter.alpha(1);
}

export function drawStormStrike(painter, strike, sheets) {
  if (strike.time < strike.warn) {
    return;
  }

  drawFxFrame(painter, sheets, {
    name: 'thunder',
    frame: fxFrameAt('thunder', strike.time - strike.warn),
    x: strike.x,
    y: strike.y,
    scale: strike.great ? GREAT_SCALE : 1,
  });
}
