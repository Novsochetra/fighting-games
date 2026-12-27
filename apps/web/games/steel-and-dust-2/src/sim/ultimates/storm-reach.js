import { ultTargets } from './common.js';

// px round the raider he strikes in which the blow lands on the others too
const WIDE = 44;
const HIGH = 60;

// everyone a blow lands on, `target` first. Two bodies with one health take it once between them
export function struckTogether(game, player, target) {
  const { x, y } = target ?? player;
  const near = ultTargets(game)
    .filter((raider) => Math.abs(raider.x - x) <= WIDE && Math.abs(raider.y - y) <= HIGH)
    .sort((first, second) => (second === target) - (first === target));

  return near.filter(({ twin }, index) => !twin || !near.slice(0, index).includes(twin));
}
