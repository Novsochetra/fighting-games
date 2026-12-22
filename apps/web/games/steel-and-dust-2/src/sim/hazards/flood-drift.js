import { DRIFT_LOG } from '../../data/lake-hazards.js';
import { floodAt, surfaceAt } from '../../data/missions/floods.js';
import { applyHit } from '../combat/apply-hit.js';
import { jump } from '../fighters/actions.js';
import { groundAt } from '../stage/terrain.js';
import { hazardAttacker } from './hazard-attacker.js';

// what the high water carries over the causeway in turn, each by how far its art reaches and how
// tall it stands out of the water; the storm comes from the left, and so do they
export const FLOTSAM = [
  { halfWidth: 32, height: 14 },
  { halfWidth: 22, height: 16 },
  { halfWidth: 27, height: 7 },
];
const FIRST = 150;
const EVERY = 330;
const SPEED = 1.3;
const HURRY = 0.16;
export const DRIFT_RISE = 34;
const OFF_SCREEN = 44;
const ON_FOOT = new Set(['idle', 'walk', 'run']);

export function startFloodDrift(game) {
  game.floodDrift ??= { time: 0, sent: 0, pieces: [] };
}

const rowAt = (game, x) => surfaceAt(game.terrain, x) ?? groundAt(game.terrain, x);

// under this much water a piece floats; a stone that stands out of the flood stops it
const floatsAt = (game, x) => groundAt(game.terrain, x) >= rowAt(game, x) - 2;

// it comes in over the drowned edge of the screen, or up out of the water at the foot of the last
// stone that stands on that side
function startOf(game) {
  const { left, right } = game.arena;
  const middle = (left + right) / 2;
  let from = null;
  for (let x = left; x < middle; x += 4) {
    if (!floatsAt(game, x)) {
      from = x + 4;
    }
  }

  return from === null ? left - OFF_SCREEN : from + FLOTSAM[0].halfWidth;
}

function send(game, drift) {
  const x = startOf(game);
  if (!floatsAt(game, Math.max(x, game.arena.left))) {
    return;
  }

  const kind = drift.sent % FLOTSAM.length;
  drift.sent++;
  drift.pieces.push({ x, y: rowAt(game, x), kind, time: 0, sinking: 0, struck: [] });
  game.io.sfx('splash', false, { x, vol: 0.6 });
}

function inItsWay(piece, fighter) {
  const { halfWidth, height } = FLOTSAM[piece.kind];

  return (
    fighter.state !== 'ko' &&
    fighter.state !== 'ult' &&
    fighter.y > piece.y - height &&
    Math.abs(fighter.x - piece.x) <= halfWidth
  );
}

function strike(game, piece, hero) {
  piece.struck.push(hero);
  const attacker = hazardAttacker({ x: piece.x, direction: 1, side: 'enemy' }, 'none');
  applyHit(game, {
    attacker,
    target: hero,
    move: DRIFT_LOG.hero,
    x: hero.x,
    y: hero.y - 10,
  });
}

function hopOver(game, piece, raider) {
  const ahead = raider.x - (piece.x + FLOTSAM[piece.kind].halfWidth);
  if (!raider.airborne && ON_FOOT.has(raider.state) && ahead >= 0 && ahead <= DRIFT_LOG.hopAhead) {
    jump(game, raider, { vy: DRIFT_LOG.hopVy, vx: -DRIFT_LOG.hopSpeed });
  }
}

function meet(game, piece) {
  for (const fighter of game.fighters) {
    if (fighter.side === 'enemy' && !fighter.def.wades) {
      hopOver(game, piece, fighter);
    } else if (fighter.side === 'player' && !piece.struck.includes(fighter)) {
      if (inItsWay(piece, fighter)) {
        strike(game, piece, fighter);
      }
    }
  }
}

function float(game, piece) {
  piece.time++;
  piece.y = rowAt(game, piece.x);
  const nose = piece.x + FLOTSAM[piece.kind].halfWidth + 2;
  const aground = !floatsAt(game, nose) && piece.time > DRIFT_RISE;
  if (aground || piece.sinking || nose > game.arena.right) {
    piece.sinking++;
    return;
  }

  piece.x += SPEED;
  if (piece.time > DRIFT_RISE) {
    meet(game, piece);
  }
}

// his blow calls the water up: until it stands where it is going it climbs this much faster than
// a flood does by itself (flood-rise.js)
function hurryFlood(game) {
  const flood = floodAt(game.terrain, game.arena.left);
  if (flood && !flood.surge?.leads && flood.target < flood.level) {
    flood.level = Math.max(flood.target, flood.level - HURRY);
  }
}

export function updateFloodDrift(game) {
  const drift = game.floodDrift;
  if (!drift || !game.arena) {
    return;
  }

  hurryFlood(game);

  const fighting = !game.lootTime && !game.clearTime;
  if (fighting && drift.time >= FIRST && (drift.time - FIRST) % EVERY === 0) {
    send(game, drift);
  }

  drift.time++;
  for (const piece of drift.pieces) {
    float(game, piece);
  }

  drift.pieces = drift.pieces.filter(({ sinking }) => sinking < DRIFT_RISE);
}

export function sunkShare({ time, sinking }) {
  return Math.max(0, 1 - time / DRIFT_RISE, sinking / DRIFT_RISE);
}
