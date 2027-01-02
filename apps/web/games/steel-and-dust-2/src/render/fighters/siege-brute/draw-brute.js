import { SIEGE_BRUTE_COLORS } from '../../../art/siege-colors.js';
import { drawFirePit } from '../../fx/fire-pit-mark.js';
import { drawEnemyFrame } from '../enemy-sprites.js';
import { drawFloorShadow } from '../floor-shadow.js';
import { recolouring } from '../recolour.js';

const SHADOW_HALF = 50;
const LAMPS_OUT = recolouring('siegeOut', SIEGE_BRUTE_COLORS.lampsOut);
// where the lamps of the pose he goes out in are, from his feet: his tank is the highest
const LAMPS_TALL = 94;
const WIDE = 130;
const TALL = 152;

// his lamps go out from his tank down: over that row he is drawn again in the inks of dead glass
function darken(painter, { sheets, at, lit }) {
  const { context } = painter;
  const row = Math.round(LAMPS_TALL * lit);
  context.save();
  context.beginPath();
  context.rect(at.x - WIDE, at.y - TALL, WIDE * 2, TALL - row);
  context.clip();
  drawEnemyFrame(painter, sheets, { ...at, recolour: LAMPS_OUT });
  context.restore();
}

const isKneeling = ([strip, frame]) => strip === 'ko' && frame === 0;

// a copy in other inks takes a moment to make: made before he comes, unseen, it holds up no blow later
function readyDarkLamps(painter, sheets, at) {
  painter.alpha(0);
  drawEnemyFrame(painter, sheets, { ...at, frame: ['ko', 0], recolour: LAMPS_OUT });
  painter.alpha(1);
}

function drawHim(painter, options, { at, drawFigure }) {
  const { fighter: boss, ink, sheets, floorAt } = options;
  const { duel } = boss;
  const shadow = { x: boss.x, half: SHADOW_HALF, above: duel.above, ink: SIEGE_BRUTE_COLORS.shade };
  drawFloorShadow(painter, { ...shadow, floorAt });
  if (ink) {
    drawEnemyFrame(painter, sheets, { ...at, tint: ink });
  } else {
    drawFigure(painter, options, at);
  }

  if (duel.lit !== null && duel.lit < 1 && isKneeling(duel.pose)) {
    darken(painter, { sheets, at, lit: duel.lit });
  }
}

export function drawSiegeBrute(painter, options, { at: placed, drawFigure }) {
  const { fighter: boss, sheets, fxSheets } = options;
  const { duel } = boss;
  if (!duel) {
    return;
  }

  const shiver = duel.shivers * ((duel.time >> 1) % 2);
  const x = Math.round(placed.x) + shiver;
  const at = { ...placed, x, y: Math.round(placed.y - duel.above) };
  for (const mark of duel.marks) {
    drawFirePit(painter, fxSheets, { ...mark, tick: duel.time });
  }

  if (duel.hidden) {
    readyDarkLamps(painter, sheets, at);
  } else {
    drawHim(painter, options, { at, drawFigure });
  }
}
