import { BOAT } from '../../data/boats.js';
import { heroesOf } from '../coop/heroes.js';
import { carries, isConvoy, paceOf, sail } from './boat-motion.js';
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

// on its swell a boat keeps between the closest and the widest gap from the boat ahead and the one
// behind, and stops at its mooring
function paceInConvoy(game, convoy, i) {
  const boat = convoy[i];
  const ahead = convoy[i + 1];
  const behind = convoy[i - 1];
  let pace = paceOf(game, boat);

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

  convoy.forEach((boat, i) => {
    const distance = paceInConvoy(game, convoy, i);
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
