import { FX_COLORS } from '../../art/fx-colors.js';
import { BOAT_KINDS } from '../../data/boats.js';
import { WORLD_SIZE } from '../../data/fx-sprites.js';
import { leadHero } from '../coop/heroes.js';
import { addDust, addSparks } from '../fx/particles.js';
import { addBurst } from '../summons/bursts.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { EPSILON, isWet, wades } from './boat-motion.js';

const BELL_EVERY = 150;
// a ferry's bell goes on ringing on the way, softer than where it waits
const ON_THE_WAY = { vol: 0.4 };
// how near a hero has to come before a waiting boat rings for him
const EARSHOT = 230;
// a footfall is felt more than heard, or half a minute of it would tire
const THUD = { vol: 0.3, rate: 0.55 };

// the boat's own voice, by what it does (`calls` on its kind); its trunk goes up with it (`calledAt`)
function call(game, boat, key) {
  Object.assign(boat, { calledAt: game.tickCount, sprays: false });
  game.io.sfx(key, false, { x: boat.x + boat.width / 2 });
}

function ringForHeroes(game, boat, key) {
  boat.bell = Math.max(0, (boat.bell ?? 0) - 1);
  if (boat.bell > 0 || Math.abs(leadHero(game).x - boat.x) > EARSHOT) {
    return;
  }

  boat.bell = BELL_EVERY;
  game.io.sfx(key, false, { x: boat.x + boat.width / 2 });
}

// nothing rings while something passes over it (wing-shadow.js), and the first stroke comes as that ends
function ringOnTheWay(game, boat, key) {
  boat.bell = Math.max(0, (boat.bell ?? BELL_EVERY) - 1);
  const hushed = boat.hush && game.tickCount >= boat.hush.from && game.tickCount < boat.hush.to;
  if (boat.bell > 0 || hushed) {
    return;
  }

  boat.bell = BELL_EVERY;
  game.io.sfx(key, false, { x: boat.x + boat.width / 2, ...ON_THE_WAY });
}

// once in its pool, with nobody to fight, it drinks and blows
function drink(game, boat) {
  Object.assign(boat, { hasDrunk: true, calledAt: game.tickCount, sprays: true });
  game.io.sfx('splash', false, { x: boat.x + boat.width });
}

function callOnTheWay(game, boat, calls) {
  if (!boat.hasDrunk && wades(boat)) {
    drink(game, boat);
  } else if (calls.way && !boat.hasLanded) {
    ringOnTheWay(game, boat, calls.way);
  }
}

export function callOut(game, boat) {
  const { calls } = BOAT_KINDS[boat.kind] ?? {};
  if (!calls) {
    return;
  }

  if (!boat.sailing) {
    ringForHeroes(game, boat, calls.waiting);
  } else if (!boat.hasLeft) {
    Object.assign(boat, { hasLeft: true, bell: BELL_EVERY });
    call(game, boat, calls.off);
  } else if (!boat.hasLanded && boat.x >= boat.mooring) {
    boat.hasLanded = true;
    call(game, boat, calls.moored);
  } else {
    callOnTheWay(game, boat, calls);
  }
}

// a foot or a wheel stands before the dust it raises
const raise = (game, { sprite, x, y }) =>
  addBurst(game, { sprite, x, y, scale: WORLD_SIZE, behind: true, underfoot: true });

function footfall(game, boat, { x, heard }) {
  const { feet, puff } = BOAT_KINDS[boat.kind].gait;
  const y = boat.y + feet;
  if (isWet(boat, x)) {
    addSparks(game, { x, y: y - 2, count: 6, color: FX_COLORS.foam, speed: 1.6 });
  } else if (puff) {
    raise(game, { sprite: puff, x, y });
  } else {
    addDust(game, { x, y, count: 6 });
  }

  if (heard) {
    game.io.sfx('land', false, { x, ...THUD });
  }
}

// bit by bit behind a wheel, over dry ground
function trail(game, boat, step) {
  const { feet, trails } = BOAT_KINDS[boat.kind].gait;
  if (!trails || step % trails.every !== 0) {
    return;
  }

  for (const x of trails.at.map((dx) => boat.x + dx)) {
    if (!isWet(boat, x)) {
      raise(game, { sprite: trails.sprite, x, y: boat.y + feet });
    }
  }
}

const inSight = ({ left, right }, x) => x > left - 20 && x < right + 20;

// a convoy's boat goes a known way: its strides are a hair longer or shorter for it to be a whole number of
// cycles, so a beast comes to its stand on the step it set out from
function strideOver({ way = 0, x, mooring }, { frames, stride }) {
  if (mooring === undefined) {
    return stride;
  }

  const whole = way + mooring - x;
  const cycles = Math.max(1, Math.round(whole / (frames * stride)));

  return whole / (cycles * frames);
}

// how far a boat has gone in frames of its gait, by its way alone
export const wayInSteps = (boat, gait) =>
  (gait.starts ?? 0) + (boat.way ?? 0) / strideOver(boat, gait) + EPSILON;

export const stepsGone = (boat, gait) => Math.floor(wayInSteps(boat, gait));

export function tread(game, boat) {
  const { gait } = BOAT_KINDS[boat.kind] ?? {};
  if (!gait) {
    return;
  }

  const steps = stepsGone(boat, gait);
  const edges = screenEdges(game);
  for (let step = (boat.steps ?? steps) + 1; step <= steps; step++) {
    for (const [frame, dx, heard] of gait.falls) {
      const x = boat.x + dx;
      if (step % gait.frames === frame && inSight(edges, x)) {
        footfall(game, boat, { x, heard });
      }
    }

    trail(game, boat, step);
  }

  boat.steps = steps;
}
