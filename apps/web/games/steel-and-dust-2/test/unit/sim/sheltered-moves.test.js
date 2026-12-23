import { describe, expect, it } from 'vitest';
import { drawDangerZone } from '../../../src/render/fighters/danger-zone.js';
import { createPainter } from '../../../src/render/painter.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { createRecordingContext } from '../../support/recording-canvas.js';
import { buildTerrain, useTerrain } from '../../support/terrain-game.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';
import { drawnRects } from '../render/ambient/ambient-recorder.js';

const ROAD = 184;
const STONE = [
  [160, 0],
  [160, 16],
  [192, 16],
  [192, 0],
];

const SWING = [0, -30, 100, 26];

function swingGame({ ground = [], sheltered = true } = {}) {
  const heard = [];
  const game = createPlayingGame({ io: { sfx: (key) => heard.push(key) } });
  useTerrain(game, buildTerrain({ ground }));
  game.arena = { left: 0, right: 384 };
  game.player.x = 150;
  game.crates = [];

  spawnEnemy(game, 'khan', 1);
  const { boss } = game;
  Object.assign(boss, { entering: false, x: 260, y: ROAD, facing: -1 });
  boss.def = { ...boss.def, reach: { swipe: SWING } };
  startMove(game, boss, 'swipe');
  boss.move = { ...boss.move, lane: 'reach', sheltered, hitbox: SWING };

  return { game, boss, heard };
}

function swing(options) {
  const setting = swingGame(options);
  const { game, boss } = setting;
  const { hp } = game.player;
  runTicks(game, boss.move.startup + boss.move.active);

  return { ...setting, hurt: game.player.hp < hp };
}

describe('a level swing that a stone stops', () => {
  it('leaves whoever stands behind the stone alone, with a clang off it', () => {
    const { hurt, heard } = swing({ ground: STONE });

    expect(hurt).toBe(false);
    expect(heard).toContain('break');
  });

  it('strikes over a bare road, and any other move strikes through a stone', () => {
    expect(swing().hurt).toBe(true);
    expect(swing({ ground: STONE, sheltered: false }).hurt).toBe(true);
  });

  it('marks its lane only as far as the stone, so the lee is there to see', () => {
    const { game, boss } = swingGame({ ground: STONE });
    runTicks(game, 4);
    expect(boss.laneEnd).toBeLessThanOrEqual(boss.x - 184);
    expect(boss.stone.top).toBe(ROAD - 16);

    const { context, log } = createRecordingContext(null);
    drawDangerZone(createPainter(context), boss, 0, ROAD);
    const [lane] = drawnRects(log);
    expect(lane.width).toBeCloseTo(boss.laneEnd, 0);
  });
});
