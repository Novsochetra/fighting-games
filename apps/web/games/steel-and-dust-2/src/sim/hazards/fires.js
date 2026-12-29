import { FIRE_REACH } from '../../data/bat-stream.js';

export function createFires(fires = []) {
  return fires.map((fire) => ({ ...fire, bows: 0 }));
}

export const shelters = (fire) => fire.round > 0;

export function inFirelight(game, fighter) {
  return game.fires.some(
    (fire) =>
      shelters(fire) &&
      Math.abs(fighter.x - fire.x) <= fire.round &&
      Math.abs(fighter.y - fire.floor) <= FIRE_REACH,
  );
}

// a wind lays its flame flat, to the right or to the left, for so many ticks
export function bowFire(fire, direction, ticks) {
  Object.assign(fire, { bows: ticks, bowsTo: direction });
}

export function updateFires(game) {
  for (const fire of game.fires) {
    fire.bows = Math.max(0, fire.bows - 1);
  }
}
