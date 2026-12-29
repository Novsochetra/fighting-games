import { SMOKE_CLOUD } from '../../data/bat-stream.js';
import { streamShares } from './bat-stream.js';

// a clay pot of smoke broken at a spot on the floor leaves a low cloud there, which hides who stands
// in it for a while and hurts no one
export function leaveSmoke(game, { x, y, ticks = SMOKE_CLOUD.ticks, width = SMOKE_CLOUD.width }) {
  const seed = Math.abs(Math.round(x)) % 997;
  game.smokeClouds.push({ x, y, width, ticks, time: 0, seed });
  game.io.sfx('smokePot');
}

// the bats' own wind carries it off to the left and thins it out sooner
export function updateSmokeClouds(game) {
  if (!game.smokeClouds.length) {
    return;
  }

  const { push } = streamShares(game);
  for (const cloud of game.smokeClouds) {
    cloud.time += push > 0.5 ? 2 : 1;
    cloud.x -= SMOKE_CLOUD.drift + push * 0.9;
    cloud.lean = (cloud.lean ?? 0) * 0.93;
  }

  game.smokeClouds = game.smokeClouds.filter((cloud) => cloud.time < cloud.ticks);
}
