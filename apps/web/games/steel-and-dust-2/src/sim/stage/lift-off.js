import { heroesOf } from '../coop/heroes.js';
import { missionOf } from './mission.js';

// how far beside its deck the last of them stands before it goes
const CLEAR = 12;

const isClearOf = (hero, exit) => {
  const left = exit.x + exit.shift;

  return hero.x < left - CLEAR || hero.x > left + exit.width + CLEAR;
};

// a cradle that is wanted again above (`liftsOff`) is wound up once the last hero has stepped off it;
// it lay on the ground, so only its picture leaves (render/ride/lifted-off.js)
export function stepLiftOff(game) {
  const { stage } = game;
  const exit = missionOf(game).zones[stage.zoneIndex - 1]?.exit;
  if (!exit?.liftsOff || stage.exit) {
    return;
  }

  if (stage.liftOff !== undefined) {
    stage.liftOff++;
    return;
  }

  const staying = heroesOf(game).filter(({ away, out }) => !away && !out);
  if (staying.every((hero) => isClearOf(hero, exit))) {
    stage.liftOff = 0;
    game.io.sfx('creak');
  }
}
