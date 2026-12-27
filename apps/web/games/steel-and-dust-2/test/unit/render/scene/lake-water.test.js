import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { LAKE } from '../../../../src/data/boats.js';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { createPainter } from '../../../../src/render/painter.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { drawLakeWater, drawWakes } from '../../../../src/render/scene/lake-water.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createChaseGame } from '../../../support/lake-game.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });

function record(game) {
  const { context, log } = createRecordingContext(null);
  drawLakeWater(createPainter(context), { game, sheets, cameraX: game.camera.x });

  return log;
}

function recordWakes(game) {
  const { context, log } = createRecordingContext(null);
  drawWakes(createPainter(context), { game, sheets, cameraX: game.camera.x });

  return log;
}

const draws = (log, file) => log.filter((line) => line.startsWith(`drawImage(img(${file})`)).length;

describe('the water and the decks under the raid', () => {
  it('mark the deck under a falling bomb in red', () => {
    const { game } = createChaseGame();
    game.lakeRaid.bombs.push({ x: game.player.x, y: 120, vx: 0, vy: 1, batted: false });

    expect(record(game)).toContain(`fillStyle=${FX_COLORS.telegraph}`);
  });

  it('lay the warning ring flat under a falling bomb, added onto the deck, closing in as it drops', () => {
    const { game } = createChaseGame();
    const ringFrame = (y) => {
      game.lakeRaid.bombs = [{ x: game.player.x, y, vx: 0, vy: 1, batted: false }];
      const log = record(game);
      const ring = log.find((line) => line.startsWith('drawImage(img(bomb-ring.png)'));

      return { frame: Number(ring.split(',')[1]) / LAKE_SPRITES.bombRing.frameWidth, ring, log };
    };

    const high = ringFrame(80);
    const low = ringFrame(170);
    expect(high.log).toContain('globalCompositeOperation=lighter');
    expect(high.ring.endsWith(`,${LAKE_SPRITES.bombRing.frameWidth},10)`)).toBe(true);
    expect(low.frame).toBeGreaterThan(high.frame);
  });

  it('play the spout where a bomb fell in through its frames', () => {
    const { game } = createChaseGame();
    const spoutFrame = (time) => {
      game.lakeRaid.spouts = [{ x: 200, y: LAKE.level, time }];
      const log = record(game);
      const spout = log.find((line) => line.startsWith('drawImage(img(water-blast.png)'));

      return Number(spout.split(',')[1]) / LAKE_SPRITES.waterBlast.frameWidth;
    };

    expect([0, 6, 18, 35].map(spoutFrame)).toEqual([0, 1, 3, 5]);
  });

  it('turn a deck fire now and then, so its flames lick', () => {
    const { game, deck } = createChaseGame();
    game.lakeRaid.fires = [{ deck, dx: 0, time: 0, singe: 0 }];
    const turned = [0, 7].map((tick) => {
      game.tickCount = tick;
      const log = record(game);
      const fire = log.findIndex((line) => line.startsWith('drawImage(img(fire.png)'));

      return log[fire - 1] === 'scale(-1,1)';
    });

    expect(turned).toEqual([false, true]);
  });

  it('mark nothing under a bomb over open water', () => {
    const { game, deck } = createChaseGame();
    game.lakeRaid.bombs.push({ x: deck.x - 13, y: 120, vx: 0, vy: 1, batted: false });

    expect(record(game)).not.toContain(`fillStyle=${FX_COLORS.telegraph}`);
  });

  it('draw a drifting log with its spray curling ahead of its leading end, the way it drifts', () => {
    const { game } = createChaseGame();
    game.boats = [];
    const x = game.camera.x + 200;
    game.lakeRaid.logs.push({ x, y: 184, time: 0, struck: [] });
    const log = record(game);
    const { frameWidth, frameHeight, anchorX, anchorY } = LAKE_SPRITES.spray;
    const lead = Math.round(x - 45 + 30);

    expect(draws(log, 'log.png')).toBe(1);
    expect(log).not.toContain('scale(-1,1)');
    expect(log).toContain(
      `drawImage(img(spray.png),0,0,${frameWidth},${frameHeight},${lead - anchorX},${LAKE.swell + 3 - anchorY},${frameWidth},${frameHeight})`,
    );
  });

  it('draw what a flood carries by its own picture, the spray at the leading end of that', () => {
    const { game } = createChaseGame();
    game.boats = [];
    const x = Math.round(game.camera.x) + 200;
    const art = { name: 'pdCanalDrift', frame: 2 };
    game.lakeRaid.logs.push({ x, y: 184, time: 0, struck: [], art });
    const log = record(game);
    const { frameWidth, frameHeight, anchorX, anchorY } = LAKE_SPRITES.pdCanalDrift;
    const lead = x - frameWidth / 2 + 30 - LAKE_SPRITES.spray.anchorX;

    expect(draws(log, 'log.png')).toBe(0);
    expect(log).toContain(
      `drawImage(img(pd-drift-canal.png),${2 * frameWidth},0,${frameWidth},${frameHeight},${x - anchorX},${184 + 10 - anchorY},${frameWidth},${frameHeight})`,
    );
    expect(log.find((line) => line.startsWith('drawImage(img(spray.png)')).split(',')[5]).toBe(
      String(lead),
    );
  });

  it('trail a wake on the lake only, never across the pier a boat casts off from', () => {
    const { game } = createChaseGame();
    const lake = game.terrain.water.find((span) => span.lake);
    const log = recordWakes(game);

    expect(log).toContain(`rect(${lake.from + 20},0,${lake.to - lake.from - 40},216)`);
    expect(log.indexOf('clip()')).toBeLessThan(log.findIndex((line) => line.includes('wake.png')));
  });

  it('trail the wakes of all boats on a lake inside one clip', () => {
    const { game } = createChaseGame();
    const log = recordWakes({ ...game, camera: { x: game.boats[0].x - 40 } });

    expect(draws(log, 'wake.png')).toBeGreaterThan(1);
    expect(log.filter((line) => line === 'clip()')).toHaveLength(1);
  });

  it('trail foam behind the boats under way, not behind boats still moored', () => {
    const { game } = createChaseGame();
    expect(draws(recordWakes(game), 'wake.png')).toBeGreaterThan(0);

    game.boats.forEach((boat) => Object.assign(boat, { sailing: false }));
    expect(recordWakes(game)).toEqual([]);
  });

  it('draw nothing, not even a reset alpha, on a road with no boats and nothing in the air', () => {
    const { game } = createChaseGame();
    game.boats = [];

    expect(record(game)).toEqual([]);
  });

  it('draw nothing on a road without a raid', () => {
    const { game } = createChaseGame();
    game.lakeRaid = null;

    expect(record(game)).toEqual([]);
  });

  it('trail the wake of the water they are on', () => {
    const { game } = createChaseGame();
    const water = game.terrain.water.map((span) => ({ ...span, wash: 'teal' }));
    const log = recordWakes({ ...game, terrain: { ...game.terrain, water } });

    expect(draws(log, 'sp-wake.png')).toBeGreaterThan(0);
    expect(draws(log, 'wake.png')).toBe(0);
  });
});
