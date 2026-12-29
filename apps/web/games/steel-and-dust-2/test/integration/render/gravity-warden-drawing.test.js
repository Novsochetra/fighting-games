import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { GRAVITY_WARDEN_MOVES } from '../../../src/data/enemies/moves/gravity-warden-moves.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { createView } from '../../../src/render/create-view.js';
import { drawFighter } from '../../../src/render/fighters/draw-fighter.js';
import { drawGroundHazards, drawProjectiles } from '../../../src/render/fx/hazards.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { FakeImage } from '../../support/fake-image.js';
import {
  duelWithGravityWarden,
  heal,
  meetGravityWarden,
} from '../../support/gravity-warden-duel.js';
import { createGridContext } from '../../support/grid-canvas.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const END_LASTS = 420;

function onTheGrid() {
  const { context, misses, counts } = createGridContext();
  const view = createView({
    context,
    createCanvas: (width, height) => Object.assign(new RecordingCanvas(), { width, height }),
    createImage: () => new FakeImage(),
    baseUrl: '',
  });

  function draw(game) {
    const { painter, fxSheets, enemySheets } = view;
    const { boss, tickCount, terrain } = game;
    const floorAt = (x) => groundAt(terrain, x);
    const cameraX = Math.round(game.camera.x);
    context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, -cameraX * RENDER_SCALE, 0);
    drawGroundHazards(painter, game.projectiles, fxSheets, { floorAt, cameraX });
    drawFighter(painter, { fighter: boss, enemySheets, fxSheets, tickCount, floorAt, cameraX });
    drawProjectiles(painter, game.projectiles, fxSheets);
  }

  return { draw, misses, counts };
}

function playAndDraw(game, ticks) {
  const { draw, misses, counts } = onTheGrid();
  for (let i = 0; i < ticks; i++) {
    runTicks(game, 1);
    heal(game);
    draw(game);
  }

  return { misses: [...new Set(misses)], draws: counts.draws };
}

describe('the Gravity Warden as he is drawn', () => {
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(Object.keys(GRAVITY_WARDEN_MOVES))('keeps to the pixel grid through %s', (name) => {
    const rises = name === 'wardenRise';
    const game = rises ? meetGravityWarden() : duelWithGravityWarden();
    if (!rises) {
      startMove(game, game.boss, name);
    }

    const { misses, draws } = playAndDraw(game, moveLength(GRAVITY_WARDEN_MOVES[name]));
    expect(misses).toEqual([]);
    expect(draws).toBeGreaterThan(0);
  });

  it('keeps to it to the end, as his last light goes out', () => {
    const game = duelWithGravityWarden();
    game.boss.hp = 0;
    knockOut(game, game.boss, 1);
    expect(playAndDraw(game, END_LASTS).misses).toEqual([]);
  });
});
