import { FX_COLORS } from '../../art/fx-colors.js';
import { PIECE_TURNS } from '../../data/goods-pieces.js';
import { missionOf } from '../stage/mission.js';
import { fxBetween, fxRandom } from './fx-random.js';
import { addLyingDust } from './lying-dust.js';
import { isInWater } from './particles.js';
import { ownFeet } from './soil.js';

const LIFE = 92;
// from the largest down: two of the first, as a jar has but one mouth
const SHAPES = [0, 1, 2, 1, 2, 0, 2, 1, 2];
const GRAINS = 7;

export const breaksInPieces = (game) => Boolean(game.stage && missionOf(game).goodsPieces);

function throwPiece(game, { ware, x, y, shapes, spread, goesAt }, place) {
  const away = place % 2 ? 1 : -1;
  const shape = shapes[place % shapes.length];
  const { shallows = [] } = missionOf(game);

  game.particles.push({
    ...{ kind: 'piece', ware, shape, shallows, ...(goesAt && { goesAt }) },
    ...{ x: x + away * fxBetween(game, 1, 7), y: y + fxBetween(game, -8, 6) },
    ...{
      vx: away * spread * fxBetween(game, 0.3, 1.5 + 0.4 * shape),
      vy: -fxBetween(game, 1, 2.9 + 0.3 * shape),
    },
    ...{ turn: Math.floor(fxRandom(game) * PIECE_TURNS), bounced: false, resting: false },
    ...{ life: LIFE - Math.floor(fxBetween(game, 0, 34)), maxLife: LIFE },
  });
}

function throwGrain(game, { grain, x, y }) {
  const color = FX_COLORS.wareGrains[grain];

  game.particles.push({
    ...{ kind: 'grit', color, x: x + fxBetween(game, -6, 6), y: y + fxBetween(game, -4, 6) },
    ...{ vx: fxBetween(game, -1.5, 1.5), vy: fxBetween(game, -2.2, -0.4), life: 48, maxLife: 48 },
  });
}

// goods broken on a road that has pieces drawn for them (`goodsPieces`): shards of their own ware round (x, y), and over a
// dry `floor` the low dust they came down in. `grain`: what runs out of them, if not of the ware; `brief` ones fly half as far
// and go in crumbs as soon as they are down at the floor again
export function throwPieces(game, { ware, x, y, floor, ...more }) {
  const { shapes = SHAPES, count = shapes.length, grain = ware, brief } = more;
  const flight = brief ? { spread: 0.5, goesAt: floor } : { spread: 1 };
  for (let place = 0; place < count; place++) {
    throwPiece(game, { ware, x, y, shapes, ...flight }, place);
  }

  for (let i = 0; i < GRAINS; i++) {
    throwGrain(game, { grain, x, y });
  }

  if (!isInWater(game, { x, y: floor })) {
    addLyingDust(game, { sprite: ownFeet(game).lands, x, y: floor, behind: true });
  }
}
