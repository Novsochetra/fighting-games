import { FX_SPRITES, WORLD_SIZE } from '../../data/fx-sprites.js';
import { floorBelow } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';
import { dustEdges, dustRuns } from './dust-runs.js';
import { dustColor } from './particles.js';

// over an edge a few grains go down, and over a deep one a thin wisp with them
const GRAINS = { least: 8, count: 5, life: 34 };
const WISP_LEAST = 18;
const HALF_WISP = 8;

function dropGrains(game, { x, y, way }) {
  for (let i = 0; i < GRAINS.count; i++) {
    game.particles.push({
      ...{ kind: 'grit', x: x + way * (1 + i), y: y - 1 - (i % 2) },
      ...{ vx: way * (0.2 + 0.13 * i), vy: -0.3 * (i % 3) },
      ...{ life: GRAINS.life + 3 * i, maxLife: GRAINS.life, color: dustColor(game) },
    });
  }
}

function dropWisp(game, sprite, { x, y, drop }) {
  const lies = [{ from: -HALF_WISP, to: HALF_WISP, shift: 0, floor: drop - 1 }];
  addBurst(game, { sprite, x, y, scale: WORLD_SIZE, lies });
}

function spill(game, { sprite, edges, x }) {
  const wisp = sprite.includes('Stone') ? 'pkSpillStone' : 'pkSpill';
  for (const { at, way, y, drop } of edges) {
    const edge = { x: x + at + way, y, way, drop };
    if (drop >= GRAINS.least) {
      dropGrains(game, edge);
    }

    if (drop >= WISP_LEAST) {
      dropWisp(game, wisp, edge);
    }
  }
}

// a burst of dust that lies on the floor it spreads over (`lies`, the runs of dust-runs.js)
export function addLyingDust(game, { sprite, x, y, ...rest }) {
  const floorAt = (column, from) => floorBelow(game.terrain, column, from);
  const { frameWidth, frameHeight } = FX_SPRITES[sprite];
  const spot = { x: Math.round(x), y: Math.round(y) };
  const cloud = { ...spot, reach: frameWidth / 2, high: frameHeight };

  addBurst(game, {
    ...{ sprite, ...spot, scale: WORLD_SIZE, ...rest },
    lies: dustRuns(floorAt, cloud),
  });
  spill(game, { sprite, edges: dustEdges(floorAt, cloud), x: spot.x });
}
