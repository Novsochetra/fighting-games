import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { HIVE_TITAN_MOVES } from '../../../src/data/enemies/moves/hive-titan-moves.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { createView } from '../../../src/render/create-view.js';
import {
  drawHiveTitanBehind,
  drawHiveTitanOver,
} from '../../../src/render/fighters/hive-titan/draw-hive-titan.js';
import { drawGroundHazards, drawProjectiles } from '../../../src/render/fx/hazards.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { FakeImage } from '../../support/fake-image.js';
import { createGridContext } from '../../support/grid-canvas.js';
import { banteayChhmar, duelWithHiveTitan, meetHiveTitan } from '../../support/hive-titan-duel.js';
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
    const { painter } = view;
    const cameraX = Math.round(game.camera.x);
    const scene = { game, view, mission: banteayChhmar, cameraX };
    painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, -cameraX * RENDER_SCALE, 0);
    drawHiveTitanBehind(painter, scene);
    drawGroundHazards(painter, game.projectiles, view.fxSheets);
    drawHiveTitanOver(painter, { ...scene, boss: game.boss });
    drawProjectiles(painter, game.projectiles, view.fxSheets);
  }

  return { draw, misses, counts };
}

function playAndDraw(game, ticks) {
  const { draw, misses, counts } = onTheGrid();
  for (let i = 0; i < ticks; i++) {
    runTicks(game, 1);
    game.player.hp = game.player.maxHp;
    draw(game);
  }

  return { misses: [...new Set(misses)], draws: counts.draws };
}

describe('the Hive Titan as he is drawn', () => {
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(Object.keys(HIVE_TITAN_MOVES))('keeps to the pixel grid through %s', (name) => {
    const rises = name === 'hiveTitanRise';
    const game = rises ? meetHiveTitan() : duelWithHiveTitan();
    if (!rises) {
      startMove(game, game.boss, name);
    }

    const { misses, draws } = playAndDraw(game, moveLength(HIVE_TITAN_MOVES[name]));
    expect(misses).toEqual([]);
    expect(draws).toBeGreaterThan(0);
  });

  it('keeps to it to the end, when he gives back the sun and bursts', () => {
    const game = duelWithHiveTitan();
    game.boss.duel.gongs[0].ready = true;
    game.boss.hp = 0;
    knockOut(game, game.boss, 1);
    expect(playAndDraw(game, END_LASTS).misses).toEqual([]);
    expect(game.boss.duel.face.gone).toBe(true);
  });
});
