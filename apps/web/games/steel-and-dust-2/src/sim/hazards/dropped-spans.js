import { COLORS } from '../../art/colors.js';
import { DROPPED_SPAN } from '../../data/dropped-spans.js';
import { FALLING_PLANKS } from '../../data/lake-hazards.js';
import { applyHit } from '../combat/apply-hit.js';
import { hurtBox, overlaps } from '../combat/boxes.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText } from '../fx/effects.js';
import { fxBetween } from '../fx/fx-random.js';
import { addDust } from '../fx/particles.js';
import { throwLump } from '../fx/rubble.js';
import { dropWithFloor } from '../items/drop-with-floor.js';
import { floorBelow, waterAt } from '../stage/terrain.js';
import { hazardAttacker } from './hazard-attacker.js';
import { propArt } from './prop-art.js';

const HALF = FALLING_PLANKS.width / 2;

// the row its boards come down on, or null over water and on a road whose planks just fall away
export function dryFloorUnder(game, plank) {
  if (!propArt(game, 'planks').lands || waterAt(game.terrain, plank.x)) {
    return null;
  }

  return floorBelow(game.terrain, plank.x, plank.y + 1);
}

function strike(game, plank, { target, move }) {
  const side = target.side === 'player' ? 'enemy' : 'player';
  const attacker = hazardAttacker({ x: plank.x, direction: target.facing, side }, 'none');

  return applyHit(game, { attacker, target, move, x: target.x, y: target.y - 20 });
}

const ridesOn = (plank) => (fighter) =>
  fighter.side === 'enemy' &&
  !fighter.airborne &&
  !fighter.entering &&
  fighter.y === plank.y &&
  Math.abs(fighter.x - plank.x) <= HALF;

// raiders on a span as it gives way go down with it, for a bonus each, and so does what lay on it
export function spillRaiders(game, plank) {
  if (dryFloorUnder(game, plank) === null) {
    return;
  }

  dropWithFloor(game, { x: plank.x, y: plank.y, halfWidth: HALF });
  const riders = game.fighters.filter(ridesOn(plank));
  const spilled = riders.filter((target) =>
    strike(game, plank, { target, move: DROPPED_SPAN.ridden }),
  );
  if (spilled.length) {
    game.score += FALLING_PLANKS.fallBonus * spilled.length;
    addFloatText(game, { x: plank.x, y: plank.y - 52, text: 'Dropped!', color: COLORS.gold });
  }
}

function crushUnder(game, plank, floor) {
  const { halfWidth, height, under } = DROPPED_SPAN;
  const area = { x: plank.x - halfWidth, y: floor - height, width: halfWidth * 2, height };
  for (const target of game.fighters.slice()) {
    const body = target.airborne || target.entering ? null : hurtBox(target);
    if (body && overlaps(area, body)) {
      strike(game, plank, { target, move: target.side === 'player' ? under.hero : under.raider });
    }
  }
}

function strew(game, plank, floor) {
  for (let i = 0; i < DROPPED_SPAN.lumps; i++) {
    throwLump(game, {
      x: plank.x + fxBetween(game, -HALF, HALF),
      y: floor - fxBetween(game, 2, 10),
      vx: fxBetween(game, -1.3, 1.3),
      vy: fxBetween(game, -2.6, -0.6),
      debris: 'oldBoard',
    });
  }

  for (let x = plank.x - HALF; x <= plank.x + HALF; x += 16) {
    addDust(game, { x, y: floor, count: 2 });
  }
}

// its boards crash down on the floor under it, on whoever stands there, and lie where they land
// (`lies`); true once they have
export function landBoards(game, plank, row) {
  const floor = dryFloorUnder(game, plank);
  if (floor === null || row < floor) {
    return false;
  }

  plank.lies = floor;
  crushUnder(game, plank, floor);
  strew(game, plank, floor);
  shake(game, 3, 8);
  game.io.sfx('boardsDown', false, { x: plank.x });

  return true;
}
