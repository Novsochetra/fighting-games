import { missionOf } from '../stage/mission.js';

// how far into the picture the red of a hurt hero reaches: its edge alone, half the way in, or all of it
export const WASH = { edge: 0, half: 1, full: 2 };

// a blow washes the whole picture, unless the mission sets how heavy a blow must be for that (`hurtWash`)
export function washOf(game, damage) {
  const { hurtWash } = missionOf(game);
  if (!hurtWash || damage >= hurtWash.full) {
    return WASH.full;
  }

  return damage >= hurtWash.half ? WASH.half : WASH.edge;
}

export const lowHealthWash = (game) => (missionOf(game).hurtWash ? WASH.half : WASH.full);
