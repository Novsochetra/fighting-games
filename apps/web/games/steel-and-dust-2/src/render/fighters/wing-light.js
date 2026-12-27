import { FX_SPRITES, WORLD_SIZE } from '../../data/fx-sprites.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { isOutOfReach } from '../../sim/combat/boxes.js';
import { bodyPoint } from '../../sim/fighters/body-point.js';
import { drawFxFrame } from '../fx/fx-sheets.js';
import { drawShade } from '../fx/krut-shadow.js';
import { drawBeats, drawStroke } from './wing-gusts.js';

// from this high over the floor his shadow is small, and from here down it is wide
const HIGH = 74;
const LOW = 12;
// where his wings grow out of his back as he leans into a pass
const WING_ROOTS = { ahead: -12, up: 42 };
const SHOULDERS = { up: 56 };

// on a low perch he stands on stone, and before a pass his shadow has gone ahead of him (krut-shadow.js)
const IN_HIS_NICHE = new Set(['step', 'raise', 'stone', 'rest']);

function castsNone({ state, move, moveTime, yielding, ai }) {
  if (yielding) {
    return IN_HIS_NICHE.has(yielding.phase);
  }

  if (state !== 'attack') {
    return false;
  }

  return (
    Boolean(move.noShadow && !ai.hangs) ||
    (moveTime > move.pass?.shadowAt && moveTime < move.startup)
  );
}

function shadowFor(height) {
  if (height > HIGH) {
    return { name: 'krutShadowSmall', alpha: 0.5 };
  }

  return { name: 'krutShadowMiddle', alpha: height < LOW ? 0.62 : 0.55 };
}

// over the spots where his feathers will come down his own shadow is thin, or it would hide the one under him
const THIN = 0.24;
const marksTheFloor = ({ state, move }) =>
  state === 'attack' && Boolean(move.rain || move.then === 'krutRain');

export function drawWingShadow(painter, sheets, { fighter, floor, floorAt }) {
  if (castsNone(fighter) || isOutOfReach(fighter)) {
    return;
  }

  const { x, y } = fighter;
  const shadow = shadowFor(floor - y);
  const alpha = marksTheFloor(fighter) ? THIN : shadow.alpha;
  drawShade(painter, sheets, { ...shadow, alpha, x, y: floor, floorAt });
}

function drawStreaks(painter, sheets, { time, ...at }) {
  const { frames, ticks } = FX_SPRITES[at.name];
  const frame = Math.floor(time / ticks) % frames;
  drawFxFrame(painter, sheets, { ...at, frame, scale: WORLD_SIZE });
}

export function drawWingLight(painter, sheets, { fighter, floor, floorAt }) {
  const { move, moveTime: time } = fighter;
  if (fighter.state !== 'attack') {
    return;
  }

  if (move.pass && time > move.startup && time < activeEnd(move)) {
    const at = bodyPoint(fighter, WING_ROOTS);
    drawStreaks(painter, sheets, { name: 'krutPassStreak', ...at, time, facing: fighter.facing });
  }

  if (move.stoop && time > move.stoop.dropsAt) {
    const { x, y } = bodyPoint(fighter, SHOULDERS);
    drawStreaks(painter, sheets, { name: 'krutFallStreak', x, y, time });
  }

  if (move.beatsDown && time > move.startup) {
    drawBeats(painter, sheets, { fighter, floor, floorAt });
  }

  if (move.strokeAt) {
    drawStroke(painter, sheets, { fighter, floor, floorAt });
  }
}
