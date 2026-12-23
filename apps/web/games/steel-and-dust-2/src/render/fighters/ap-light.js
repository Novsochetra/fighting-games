import { AP_COLORS } from '../../art/ap-colors.js';
import { isAmongLights } from '../../sim/bosses/ap-false-lights.js';
import { clamp } from '../../lib/math.js';
import { enemySpriteFrame } from '../../sim/enemy-animation.js';
import { drawGhostLight, drawHalo } from '../fx/ghost-glow.js';
import { drawGlow } from '../scene/lure-stamps.js';
import { drawBeadBehind } from './ap-bead.js';
import { drawFireflies, drawOverCrown } from './ap-fireflies.js';
import { isLined } from './ap-lines.js';
import { bodyShare, lookOf } from './ap-look.js';
import { drawRibbon, isOverFace } from './ap-ribbon-light.js';
import { drawStreak } from './ap-streak.js';
import { drawApTells } from './ap-tells.js';
import { OVER_COURT, behindOf, drawVeil } from './ap-veil.js';

const POOL = { wide: 40, tall: 6, fades: 130 };
// nothing close behind her is paler than this, or her face would be lost on a lit stone; `fades` is how much
// wider than in rest her light may flare before that is given up
const HELD_BACK = {
  name: 'ap-held-back',
  ...{ width: 132, height: 124, power: 0.35, loose: true },
  ramp: [AP_COLORS.palest],
  blend: 'darken',
};
const FLARES = { from: 50, fades: 8 };

// a pale pool on the floor shows where she hangs, in place of a shadow: she throws none
function drawPool(painter, { x, y }, { floor, alpha }) {
  const near = Math.max(0.2, 1 - Math.max(0, floor - y) / POOL.fades);
  drawHalo(painter, { x, y: floor, wide: POOL.wide, tall: POOL.tall, alpha: near * alpha });
}

function drawDisc(painter, boss, { look, fx }) {
  const { wide, tall, streaks, warm, turned } = look;
  const { x, y } = behindOf(boss, look);
  if (streaks) {
    drawStreak(painter, fx, { ...boss, turned });
  }

  drawVeil(painter, boss, { look, fx, share: OVER_COURT });
  drawHalo(painter, { x, y, wide, tall, alpha: look.alpha * warm, hue: 'warm' });
}

function holdBack(painter, { x, y }, { wide, alpha, warm, body }) {
  const calm = 1 - clamp((wide - FLARES.from) / FLARES.fades, 0, 1);
  drawGlow(painter, { ...HELD_BACK, x, y, alpha: alpha * body * (1 - warm) * calm });
}

// among the false lights she is one of five, but hers has a ribbon and the fireflies keep away from it
function drawHidden(painter, boss, { floor, tick }) {
  drawPool(painter, boss, { floor, alpha: 0.6 });
  drawFireflies(painter.context, boss, tick);
  drawRibbon(painter, boss, { links: 9, tick });
  drawGhostLight(painter, { x: boss.x, y: boss.y, wide: 20 });
}

function drawLit(painter, boss, { floor, fx, look, tick }) {
  const { alpha, casts, warm } = look;
  drawPool(painter, boss, { floor, alpha: alpha * casts * (1 - warm) });
  drawDisc(painter, boss, { look, fx });
  holdBack(painter, boss, look);
  if (isGone(boss) || isOverFace(boss, look)) {
    drawRibbon(painter, boss, { ...look, tick });
  }
}

// all that is drawn behind her: the pool under her and the glow behind her head.
// Leaves the painter as faint as she is herself now, for her sprite (drawApOver sets it back)
export function drawApBehind(painter, { fighter, floor, tickCount: tick, fx }) {
  if (!fighter.def.floats) {
    return;
  }

  const look = lookOf(fighter);
  if (look) {
    drawLit(painter, fighter, { floor, fx, look, tick });
  } else if (isAmongLights(fighter)) {
    drawHidden(painter, fighter, { floor, tick });
  }

  if (fighter.yielding) {
    drawBeadBehind(painter, fighter, tick);
  }

  drawOverCrown(painter, fighter, false);
  drawApTells(painter, { boss: fighter, tick });
  painter.alpha(isLined(enemySpriteFrame(fighter)) ? 0 : bodyShare(fighter));
}

export const isGone = (fighter) => Boolean(fighter.def.floats) && bodyShare(fighter) === 0;
