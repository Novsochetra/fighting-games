import { isSinking } from '../hazards/boat-wreck.js';

// the row under a deck where the lake begins
const WET = 6;

const inTheLake = (raft, { y }) => y > raft.y + WET;

// what has come to lie in the water stays where it is as the raft is drawn on: broken rafts, whoever
// went over the side, what they let go of, and the splashes they made
export function fallAstern(game, raft, passed) {
  const boats = game.boats.filter(isSinking);
  const bodies = game.fighters.filter((one) => one.state === 'ko' && inTheLake(raft, one));
  const splashes = game.summons.filter((one) => one.y !== undefined && inTheLake(raft, one));
  const gear = game.effects.filter((one) => one.kind === 'gear' && inTheLake(raft, one));

  for (const adrift of [...boats, ...bodies, ...splashes, ...gear]) {
    adrift.x -= passed;
  }

  // what floats is drawn with the lake, half in it and behind the hulls (render/scene/gallop/afloat.js)
  gear.forEach((one) => {
    one.afloat = Boolean(one.landed);
  });
}
