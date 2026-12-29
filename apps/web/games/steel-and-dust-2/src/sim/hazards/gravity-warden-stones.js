import { smoothstep } from '../../lib/math.js';
import { pebbles } from '../bosses/gravity-warden/dust.js';
import { shake } from '../fx/camera-fx.js';
import { groundAt } from '../stage/terrain.js';

const DAMAGE = 10;
const GRAVITY = 0.4;
const FASTEST = 6;
// those that jump out of the floor go up over the picture's middle and come down on their marks
const THROWN = { up: 118, rises: 34, falls: 58, later: 7 };
// a column of them that hangs in the air: how high its stones are, and how long they take to float up there
const HANGS = [
  { up: 62, frame: 1 },
  { up: 84, frame: 0 },
  { up: 104, frame: 2 },
];
const FLOATS_UP = 46;
export const STONE_HALF = 13;

const makeStone = (stone) => ({
  ...{ kind: 'wardenStone', side: 'enemy', direction: 1, speed: 0, vy: 0, time: 0 },
  ...{ damage: DAMAGE, hitTargets: new Set(), ...stone },
});

export function throwStones(game, { from, spots }) {
  spots.forEach((to, i) => {
    game.projectiles.push(
      makeStone({
        ...{ x: from.x, y: from.y, from, to, up: THROWN.up, frame: i % 2 },
        ...{ floor: groundAt(game.terrain, to), rises: THROWN.rises },
        ...{ falls: THROWN.falls + i * THROWN.later, marked: true },
      }),
    );
  });
}

// three over one spot, that fall `falls` ticks from now; he marks their spots himself
export function hangColumns(game, { spots, falls }) {
  for (const to of spots) {
    const floor = groundAt(game.terrain, to);
    HANGS.forEach(({ up, frame }, i) => {
      game.projectiles.push(
        makeStone({
          ...{ x: to, y: floor, from: { x: to + (i - 1) * 7, y: floor }, to: to + (i - 1) * 3 },
          ...{ up, frame, floor, rises: FLOATS_UP, falls: falls + i, hangs: true },
        }),
      );
    });
  }
}

export const isFalling = ({ time, falls }) => time >= falls;
export const markShare = ({ time, falls }) => Math.min(1, time / falls);

function hold(stone) {
  const { from, to, up, floor, rises, time } = stone;
  const share = smoothstep(time / rises);
  stone.x = from.x + (to - from.x) * share;
  stone.y = from.y + (floor - up - from.y) * share;
}

export function flyStone(game, stone) {
  if (!isFalling(stone)) {
    hold(stone);
    return;
  }

  stone.vy = Math.min(FASTEST, stone.vy + GRAVITY);
  stone.y += stone.vy;
  if (stone.y >= stone.floor) {
    Object.assign(stone, { y: stone.floor, dead: true });
    pebbles(game, { x: stone.x, y: stone.floor, count: 5, spread: 8, up: 2.4 });
    shake(game, 1, 5);
    game.io.sfx('wardenStone', false, { x: stone.x });
  }
}
