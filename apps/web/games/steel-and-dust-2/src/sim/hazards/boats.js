import { BOAT, BOAT_KINDS } from '../../data/boats.js';
import { heroesOf } from '../coop/heroes.js';
import { currentZone } from '../stage/mission.js';
import { carries, isConvoy, paceOf, sail, standsAboard } from './boat-motion.js';
import { roofed } from './boat-roofs.js';
import { updateRaiderBoat } from './raider-boats.js';

export const createBoats = (boats = []) =>
  boats.map((boat) => ({ ...roofed(boat), sailing: false }));

// the convoy casts off once a hero is aboard any of its boats, and never waits again
function castOff(game) {
  const convoy = game.boats.filter(isConvoy);
  const boarded = convoy.some((boat) => heroesOf(game).some((hero) => carries(boat, hero)));

  if (boarded) {
    convoy.forEach((boat) => {
      boat.sailing = true;
    });
  }
}

function isHeld(game) {
  const boats = game.boats.filter((boat) => isConvoy(boat) || boat.state === 'docked');

  return game.fighters.some(
    (fighter) => fighter.side === 'enemy' && boats.some((boat) => standsAboard(boat, fighter)),
  );
}

// a hauled ferry has nobody to fight on the way: its first raiders are not out yet, or its last are
// beaten and the road has gone on to the zone past the water
function isFree(game) {
  return !currentZone(game)?.lake || game.stage.waveIndex < 0;
}

// how many times its own pace a hauled boat makes from this tick on
function easePull(boat, free) {
  const { hauled } = BOAT_KINDS[boat.kind];
  if (!hauled || !boat.sailing) {
    return 1;
  }

  const change = (free ? hauled : 1) - (boat.pull ?? 1);
  boat.pull = (boat.pull ?? 1) + Math.sign(change) * Math.min(Math.abs(change), BOAT.pullStep);

  return Math.min(boat.pull, 1 + (boat.mooring - boat.x) / BOAT.slowsIn);
}

// a jump over boats that make more than their own pace lands on the deck it left
function carryJumpers(game, convoy, extra) {
  const [first, last] = [convoy[0], convoy[convoy.length - 1]];
  const over = ({ airborne, state, x }) =>
    airborne && state !== 'ult' && x >= first.x && x <= last.x + last.width;

  for (const hero of heroesOf(game).filter(over)) {
    hero.x += extra;
  }
}

// on its swell a boat keeps between the closest and the widest gap from the boat ahead and the one
// behind, and stops at its mooring
function paceInConvoy(game, convoy, { i, held, pull }) {
  const boat = convoy[i];
  const ahead = convoy[i + 1];
  const behind = convoy[i - 1];
  let pace = paceOf(game, boat) * pull * (held ? (BOAT_KINDS[boat.kind].laden ?? 1) : 1);

  if (ahead) {
    pace = Math.min(pace, ahead.x - BOAT.minGap - boat.width - boat.x);
  }

  if (behind) {
    pace = Math.max(pace, behind.x + behind.width + BOAT.minGap - boat.x);
    pace = Math.min(pace, behind.x + behind.width + BOAT.maxGap - boat.x);
  }

  return Math.min(pace, boat.mooring - boat.x);
}

function sailConvoy(game) {
  const convoy = game.boats.filter(isConvoy);
  const held = isHeld(game);
  const pull = convoy.length ? easePull(convoy[0], !held && isFree(game)) : 1;

  if (pull > 1) {
    carryJumpers(game, convoy, BOAT.speed * (pull - 1));
  }

  convoy.forEach((boat, i) => {
    const distance = paceInConvoy(game, convoy, { i, held, pull });
    if (boat.sailing && distance > 0) {
      sail(game, boat, distance);
    }
  });
}

export function updateBoats(game) {
  if (!game.boats.length) {
    return;
  }

  castOff(game);
  sailConvoy(game);
  for (const boat of game.boats.filter((one) => !isConvoy(one))) {
    updateRaiderBoat(game, boat);
  }

  game.boats = game.boats.filter((boat) => !boat.gone);
}
