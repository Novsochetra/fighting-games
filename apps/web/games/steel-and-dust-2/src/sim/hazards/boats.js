import { crossesAlone } from '../../data/boats.js';
import { heroesOf, ultCaster } from '../coop/heroes.js';
import { waterAt } from '../stage/terrain.js';
import { callOut, tread } from './boat-cues.js';
import { carries, isConvoy, ridesBoat } from './boat-motion.js';
import { roofed } from './boat-roofs.js';
import { countCastOffWait, mayCastOff } from './crossing.js';
import { sailConvoy } from './convoy-pace.js';
import { updateRaiderBoat } from './raider-boats.js';
import { awaitingHeroes, updateWarBoat } from './war-boat.js';

export const createBoats = (boats = []) =>
  boats.map((boat) => ({ ...roofed(awaitingHeroes(boat)), sailing: false }));

// each lake's boats go by themselves, whatever another lake of the road does
function convoysOf(game) {
  const boats = game.boats.filter(isConvoy);
  const names = [...new Set(boats.map(({ convoy }) => convoy))];

  return names.map((name) => boats.filter(({ convoy }) => convoy === name));
}

const isAlone = (convoy) => crossesAlone(convoy.map(({ kind }) => kind));

const isAshoreBehind = (game, boat, hero) =>
  !hero.airborne && hero.x < boat.x && waterAt(game.terrain, hero.x) === null;

// a boat that `waitsForAll` casts off once every hero still on the road is aboard, and waits again
// should one get off it onto the bank it leaves
function castOffAlone(game, boat) {
  const heroes = heroesOf(game).filter((hero) => !hero.away && !hero.out);
  if (heroes.length > 0 && heroes.every((hero) => ridesBoat(boat, hero))) {
    boat.sailing = true;
  } else if (boat.x < boat.mooring && heroes.some((hero) => isAshoreBehind(game, boat, hero))) {
    boat.sailing = false;
  }
}

function castOffTogether(game, convoy) {
  countCastOffWait(convoy);
  if (mayCastOff(game, convoy)) {
    convoy.forEach((boat) => {
      boat.sailing = true;
    });
  }
}

// a convoy casts off once a hero is aboard any of its boats, and never waits again
function castOff(game, convoy) {
  const boarded = convoy.some((boat) => heroesOf(game).some((hero) => carries(boat, hero)));

  if (isAlone(convoy)) {
    castOffAlone(game, convoy[0]);
  } else if (boarded) {
    castOffTogether(game, convoy);
  }
}

// it stands still for a hero's ultimate, who rushes about the screen and back to where he stood
const standsStill = (game, convoy) => isAlone(convoy) && ultCaster(game) !== null;

export function updateBoats(game) {
  if (!game.boats.length) {
    return;
  }

  for (const convoy of convoysOf(game)) {
    castOff(game, convoy);
    sailConvoy(game, convoy, standsStill(game, convoy));
  }

  updateWarBoat(game);

  for (const boat of game.boats.filter((one) => !isConvoy(one))) {
    updateRaiderBoat(game, boat);
  }

  for (const boat of game.boats) {
    callOut(game, boat);
    tread(game, boat);
  }

  game.boats = game.boats.filter((boat) => !boat.gone);
}
