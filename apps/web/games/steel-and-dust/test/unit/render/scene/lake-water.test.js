import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { createPainter } from '../../../../src/render/painter.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { drawLakeWater } from '../../../../src/render/scene/lake-water.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createChaseGame } from '../../../support/lake-game.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });

function record(game) {
  const { context, log } = createRecordingContext(null);
  drawLakeWater(createPainter(context), { game, sheets, cameraX: game.camera.x });

  return log;
}

const draws = (log, file) => log.filter((line) => line.startsWith(`drawImage(img(${file})`)).length;

describe('the water and the decks under the raid', () => {
  it('mark the deck under a falling bomb in red', () => {
    const { game } = createChaseGame();
    game.lakeRaid.bombs.push({ x: game.player.x, y: 120, vx: 0, vy: 1, batted: false });

    expect(record(game)).toContain(`fillStyle=${FX_COLORS.telegraph}`);
  });

  it('mark nothing under a bomb over open water', () => {
    const { game, deck } = createChaseGame();
    game.lakeRaid.bombs.push({ x: deck.x - 13, y: 120, vx: 0, vy: 1, batted: false });

    expect(record(game)).not.toContain(`fillStyle=${FX_COLORS.telegraph}`);
  });

  it('draw a drifting log with its spray turned to face the way it drifts', () => {
    const { game } = createChaseGame();
    game.lakeRaid.logs.push({ x: game.player.x, y: 184, time: 0, struck: [] });
    const log = record(game);

    expect(draws(log, 'log.png')).toBe(1);
    expect(log).toContain('scale(-1,1)');
  });

  it('throw spray and foam at the boats under way, not at boats still moored', () => {
    const { game } = createChaseGame();
    expect(draws(record(game), 'wake.png')).toBeGreaterThan(0);

    game.boats.forEach((boat) => Object.assign(boat, { sailing: false }));
    expect(draws(record(game), 'wake.png')).toBe(0);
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
});
