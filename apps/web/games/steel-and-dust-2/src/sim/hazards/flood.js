import { FLOOD } from '../../data/flood.js';
import { depthAt, floodAt, isDeep, surfaceAt } from '../../data/missions/floods.js';
import { waterAt } from '../../data/missions/moats.js';
import { arenaBounds, screenEdges } from '../fighters/arena-bounds.js';
import { followFloor } from '../fighters/terrain-motion.js';
import { isFightOver } from '../stage/loot-time.js';
import { climbOut, ringOut, sinkAway } from './drown.js';
import { rideDecks } from './flood-decks.js';
import { raise } from './flood-rise.js';
import { nearestShore } from './flood-shore.js';

// a dash cuts through the water, and the ultimate places the hero itself
const FREE = new Set(['dash', 'ult', 'ko']);
const LIVES = { splash: FLOOD.splashTicks, plunge: FLOOD.splashTicks, ring: FLOOD.ringTicks };

// what stirs the surface is kept on the water itself, for the road's drawing
function stir(flood, kind, x) {
  flood.stirs.push({ kind, x: Math.round(x), time: 0 });
}

function splash(game, flood, { kind, x }) {
  stir(flood, kind, x);
  game.io.sfx('splash', false, { x });
}

// out of his depth: a raider is out at once, however much health it has left, and the hero is
// carried to the nearest shore on his screen
function carryOff(game, flood, fighter) {
  const { x, y } = fighter;
  const { min, max } = arenaBounds(game, fighter);
  const shore = nearestShore(game.terrain, { x, min, max }) ?? { x, y, side: 1 };

  splash(game, flood, { kind: 'plunge', x });
  if (fighter.side === 'enemy') {
    ringOut(game, fighter, {
      level: surfaceAt(game.terrain, x),
      shore,
      text: FLOOD.ringOutText,
    });
  } else {
    const { hp } = fighter;
    climbOut(game, fighter, shore);
    // nothing hurts him once the road is won
    fighter.hp = isFightOver(game) ? hp : fighter.hp;
  }
}

// the step taken this tick only gets part of the way through the water
function wade(game, fighter, depth) {
  if (fighter.hitstop > 0 || fighter.vx === 0 || FREE.has(fighter.state)) {
    return;
  }

  fighter.x -= fighter.vx * (1 - FLOOD[depth <= FLOOD.ankle ? 'anklePace' : 'wadePace']);
  followFloor(game.terrain, fighter);

  if (fighter.animTime % FLOOD.ringEvery === 0) {
    stir(floodAt(game.terrain, fighter.x), 'ring', fighter.x);
  }
}

function meetWater(game, flood, fighter) {
  const depth = depthAt(game.terrain, fighter.x, fighter.y);
  if (depth > 0 && !fighter.wet) {
    splash(game, flood, { kind: 'splash', x: fighter.x });
  }

  fighter.wet = depth > 0;
  if (depth > FLOOD.wade) {
    carryOff(game, flood, fighter);
  } else if (depth > 0 && !fighter.airborne) {
    wade(game, fighter, depth);
  }
}

// a raider walks in along the ground; where that is drowned he swims in, to the first footing
function swimIn(game, fighter) {
  const { left, right } = screenEdges(game);
  const inside = Math.min(fighter.x - left, right - fighter.x);
  fighter.swims = isDeep(game.terrain, fighter.x, fighter.y) && inside < FLOOD.swimMost;
  if (fighter.swims) {
    fighter.y = surfaceAt(game.terrain, fighter.x) + FLOOD.swimDepth;
  }
}

// a boss is too big for the flood to take, a body out for good lies where it is, and over a lake
// the lake's own rules hold
function isTaken(game, fighter) {
  const spared = fighter.removed || fighter.def?.boss || fighter.aboard || fighter.state === 'ult';
  const lies = fighter.state === 'ko' && !fighter.airborne;

  return !spared && !lies && !waterAt(game.terrain, fighter.x)?.lake;
}

function meetFighter(game, fighter) {
  if (fighter.sinksTo) {
    sinkAway(fighter);

    return;
  }

  const flood = floodAt(game.terrain, fighter.x);
  if (!flood || !isTaken(game, fighter)) {
    return;
  }

  if (fighter.entering) {
    swimIn(game, fighter);
  } else {
    meetWater(game, flood, fighter);
  }
}

// loot floats, so it never sinks out of a wading hero's reach
function floatLoot(game) {
  for (const piece of game.loot) {
    const row = piece.carrier ? null : surfaceAt(game.terrain, piece.x);
    if (row !== null && piece.y > row + 2) {
      Object.assign(piece, { y: row + 2, vy: 0, vx: piece.vx * 0.8 });
    }
  }
}

function ageStirs(flood) {
  flood.stirs.forEach((one) => one.time++);
  flood.stirs = flood.stirs.filter(({ kind, time }) => time < LIVES[kind]);
}

export function updateFlood(game) {
  const { floods } = game.terrain;
  if (!floods) {
    return;
  }

  for (const flood of floods) {
    raise(game, flood);
    ageStirs(flood);
  }

  rideDecks(game);
  for (const fighter of game.fighters) {
    meetFighter(game, fighter);
  }

  floatLoot(game);
}
