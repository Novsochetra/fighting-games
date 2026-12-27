import { hasPerches, middleOf, perchesOf } from '../bosses/krut/places.js';
import { groundAt } from '../stage/terrain.js';

// where it leaves his raised wing, from his feet on the ledge
const TIP = { out: 34, up: 62 };
// it comes to rest on a stone no farther than this from there
const BESIDE = 32;

// how long it takes to rock over, how far it goes with it, how fast it falls between two turns, and how much of the way
// to its place it goes in a tick
const ROCKS = 15;
const SWAYS = 0.85;
const FALLS = 0.95;
const DRAWN = 0.015;

// how many times it has rocked to the right and back to the left
export const swingsOf = (time) => time / (ROCKS * 2 * Math.PI);

export function floatDown(_game, feather) {
  const { rest } = feather;
  feather.lies = feather.y >= rest.y;
  if (feather.lies) {
    feather.landed ??= feather.time;
    return;
  }

  const glide = Math.cos(feather.time / ROCKS);
  feather.x += glide * SWAYS + (rest.x - feather.x) * DRAWN;
  feather.y = Math.min(rest.y, feather.y + FALLS * (0.12 + 0.88 * glide ** 2));
}

function restFrom(game, x) {
  const stone = hasPerches(game) && perchesOf(game).find((perch) => Math.abs(perch.x - x) < BESIDE);

  return stone ? { x: stone.x, y: stone.y } : { x, y: groundAt(game.terrain, x) };
}

// it still lies there as the heroes go
export function dropKeepsake(game, boss) {
  const side = boss.x > middleOf(game).x ? -1 : 1;
  const x = boss.x + side * TIP.out;

  game.projectiles.push({
    ...{ kind: 'krutKeepsake', side: boss.side, direction: boss.facing },
    ...{ x, y: boss.y - TIP.up, rest: restFrom(game, x) },
    ...{ speed: 0, time: 0, life: Infinity },
  });
}
