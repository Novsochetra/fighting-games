import { FX_COLORS } from '../../art/fx-colors.js';
import { FX_SCALE, FX_SPRITES } from '../../data/fx-sprites.js';
import { MOAT, MOAT_SPLASH } from '../../data/moat.js';
import { addDust, addSparks } from '../fx/particles.js';
import { groundAt, waterAt } from '../stage/terrain.js';
import { addSplash } from '../summons/splashes.js';
import { fallOnBed } from './bed-fall.js';
import { nearestConvoyBoat } from './boat-motion.js';
import { climbOut, ringOut, sinkAway } from './drown.js';

// the water bursts up out of the breach, not out of a bank's rock face, however near an edge the
// body went in: as near where it fell as the splash's width allows, or mid-breach if it is wider
function splashX(water, x) {
  const middle = (water.from + water.to) / 2;
  const halfWidth = (FX_SPRITES.splash.frameWidth * FX_SCALE * MOAT_SPLASH.scale) / 2;
  const room = Math.max(0, (water.to - water.from) / 2 - halfWidth);

  return Math.min(Math.max(x, middle - room), middle + room);
}

function splash(game, x, water) {
  const at = splashX(water, x);

  addSplash(game, { x: at, y: water.level });
  game.io.sfx('splash', false, { x: at });
}

// a gap open to the air is often on a road where something pushes toward it (the wind), so a body
// hauled out of one is set well back from its edge
const AIR_BANK_IN = 40;

// the bank on the side nearer `x`, and the way from the water onto it; out of a gully a body
// climbs on the side it faces, or on its far bank (`onward`), so a fall costs the hero health but
// never the road ahead
function bankBeside(game, water, { x, facing }) {
  const nearer = x < (water.from + water.to) / 2 ? -1 : 1;
  const side = water.onward ? 1 : (water.gully && facing) || nearer;
  const bankIn = water.air ? AIR_BANK_IN : MOAT.bankIn;
  const bankX = side < 0 ? water.from - bankIn : water.to + bankIn;

  return { x: bankX, y: groundAt(game.terrain, bankX), side };
}

// in the shallows before a lake's far bank a body is out on that bank
const isLanding = (water, x) => Boolean(water.landing) && x >= water.to - water.landing;

// on the lake the hero is hauled back up onto the deck of the nearest boat
function shoreFor(game, water, body) {
  const { x } = body;
  const boat = water.lake && !isLanding(water, x) ? nearestConvoyBoat(game, x) : null;
  if (!boat) {
    return bankBeside(game, water, body);
  }

  const middle = boat.x + boat.width / 2;

  return { x: middle, y: boat.y, side: Math.sign(x - middle) || 1 };
}

function sinks(game, piece) {
  const water = waterAt(game.terrain, piece.x);

  if (!water || piece.y < water.level) {
    return false;
  }

  if (water.dry) {
    addDust(game, { x: piece.x, y: water.level, count: 2 });
  } else if (!water.air) {
    addSparks(game, { x: piece.x, y: water.level, count: 2, color: FX_COLORS.foam, speed: 1 });
  }

  return true;
}

const BURST = [-14, -7, 0, 7, 14];

function burstInDust(game, x, { level }) {
  for (const dx of BURST) {
    const over = 14 - Math.abs(dx);
    addDust(game, { x: x + dx, y: level, count: 5 });
    addDust(game, { x: x + dx, y: level - over, count: 3 });
  }

  game.io.sfx('dustBurst', false, { x });
}

// where the bed itself is a place to fall on (`bedFall`) a hero who still stands is not whisked off it
function fallsOnBed(game, fighter, water) {
  const falls = water.bedFall && fighter.side === 'player' && fighter.state !== 'ko';
  const boat = falls ? nearestConvoyBoat(game, fighter.x) : null;
  if (boat) {
    fallOnBed(game, fighter, { water, boat });
  }

  return Boolean(boat);
}

// a gap open to the air below (`air`) swallows a body without a splash
function plunge(game, fighter, water) {
  if (fallsOnBed(game, fighter, water)) {
    return;
  }

  if (water.dry) {
    burstInDust(game, fighter.x, water);
  } else if (!water.air) {
    splash(game, fighter.x, water);
  }

  if (fighter.side === 'player' || fighter.def.boss) {
    const unhurt = isLanding(water, fighter.x);
    climbOut(game, fighter, { ...shoreFor(game, water, fighter), unhurt });
  } else {
    const shore = shoreFor(game, water, { x: fighter.x });
    ringOut(game, fighter, { level: water.level, shore, dry: water.dry });
  }
}

// the ultimate places the hero itself, wherever it likes, and one who lies on the bed is down already
function fallsIn(fighter, water) {
  const isPlaced = fighter.state === 'ult' || Boolean(fighter.fallen);

  return water !== null && fighter.y >= water.level && !fighter.removed && !isPlaced;
}

export function updateMoat(game) {
  if (!game.terrain.water?.length) {
    return;
  }

  for (const fighter of game.fighters) {
    const water = waterAt(game.terrain, fighter.x);

    if (fighter.sinksTo) {
      sinkAway(fighter);
    } else if (fallsIn(fighter, water)) {
      plunge(game, fighter, water);
    }
  }

  game.loot = game.loot.filter((piece) => !sinks(game, piece));
}
