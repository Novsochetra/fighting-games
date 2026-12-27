import { AP_COLORS } from '../../art/ap-colors.js';
import { inLight } from '../fx/fine-pixels.js';
import { drawBeadHeart } from './ap-bead.js';
import { drawOverCrown } from './ap-fireflies.js';
import { bodyShare, lookOf } from './ap-look.js';
import { drawRibbon, isOverFace } from './ap-ribbon-light.js';
import { drawTurned } from './ap-turned.js';
import { drawEnemyFrame } from './enemy-sprites.js';
import { drawHair, drawWound } from './hair-at-stone.js';
import { drawLockEdges } from './hair-on-floor.js';
import { hitTint, washOf } from './hit-wash.js';
import { drawLines, isLined } from './ap-lines.js';
import { drawStoneStruck } from './stone-struck.js';

// her light goes out of her before she is out of sight, and the lines of her go last
const UNLIT = { alpha: 0.8, linesFrom: 0.5, lines: 0.45 };
const GATHERS = 0.45;

// her face and hair go dark with her light, and what is left of her then are the lines that light drew
function drawUnlit(painter, sheets, { at, share }) {
  painter.alpha((1 - share) * UNLIT.alpha * share);
  drawEnemyFrame(painter, sheets, { ...at, tint: AP_COLORS.unlit });
  if (share <= UNLIT.linesFrom) {
    painter.alpha(UNLIT.lines);
    inLight(painter.context, () => drawEnemyFrame(painter, sheets, at));
  }
}

// she comes the other way about, out of the light itself: it is laid on her till she is whole, and nothing dark
function drawGathering(painter, sheets, { at, share }) {
  painter.alpha(GATHERS * (1 - share * share));
  inLight(painter.context, () => drawEnemyFrame(painter, sheets, at));
}

function drawFading(painter, sheets, { at, look, share }) {
  const draw = look?.gathers ? drawGathering : drawUnlit;
  draw(painter, sheets, { at, share });
}

// a blow that turns her white leaves nothing of her own on it, and the gold of one she shrugs off lies over the jade
function drawTurnedUnder(painter, sheets, { fighter, at, turned, tick }) {
  const tint = hitTint(fighter, tick);
  const wash = tint ? washOf(fighter.def, tint) : 0;
  if (wash === 1) {
    return;
  }

  drawTurned(painter, sheets, { at, turned });
  if (wash > 0) {
    painter.alpha(wash);
    drawEnemyFrame(painter, sheets, { ...at, tint });
  }
}

function drawLightOnHer(painter, sheets, { fighter, at, look, share, tick }) {
  if (isLined(at.frame)) {
    drawLines(painter, sheets, { at, share, turned: look?.turned });
    painter.alpha(1);
    return;
  }

  if (look?.turned) {
    drawTurnedUnder(painter, sheets, { fighter, at, turned: look.turned * share, tick });
  }

  if (share < 1) {
    drawFading(painter, sheets, { at, look, share });
  }

  painter.alpha(1);
}

// the points her hair ends in on the floor are closed by its own dark line
function drawEdges(painter, options, share) {
  const { sheets, at } = options;
  if (isLined(at.frame)) {
    return;
  }

  painter.alpha(share);
  drawLockEdges(painter, options, () =>
    drawEnemyFrame(painter, sheets, { ...at, tint: AP_COLORS.line }),
  );
  painter.alpha(1);
}

// over her: what her light does to her, and the ribbon of it that hangs from
// her chin over her hair
export function drawApOver(painter, options) {
  const { sheets, fighter, tickCount: tick, at } = options;
  if (!fighter.def.floats) {
    return;
  }

  const look = lookOf(fighter);
  const share = bodyShare(fighter);
  const lit = { fighter, look, share, tick };
  drawHair(painter, options, () => drawLightOnHer(painter, sheets, { ...lit, at }));
  drawEdges(painter, options, share);
  drawStoneStruck(painter, { fighter, turned: look?.turned });
  drawWound(painter, options, (ends) => {
    painter.alpha(1);
    drawEnemyFrame(painter, sheets, ends);
    drawLightOnHer(painter, sheets, { ...lit, at: ends });
  });
  if (look && !isOverFace(fighter, look)) {
    drawRibbon(painter, fighter, { ...look, tick });
  }

  drawOverCrown(painter, fighter, true);
  if (fighter.yielding) {
    drawBeadHeart(painter, fighter);
  }
}
