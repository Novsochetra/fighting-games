import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { LAKE } from '../../../../src/data/boats.js';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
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

  it("turn a boat's bow spray against its painting and set it back from the stem, so it curls ahead", () => {
    const { game } = createChaseGame();
    game.boats = [game.boats[0]];
    const [boat] = game.boats;
    const { frameWidth, anchorX } = LAKE_SPRITES.spray;
    const x = boat.x + boat.width + 14 - 30;
    const left = x - (frameWidth - 1 - anchorX);
    const log = record(game);
    const turned = log.findIndex((call) => call.startsWith(`translate(${left + frameWidth},`));

    expect(turned).toBeGreaterThan(-1);
    expect(log[turned + 1]).toBe('scale(-1,1)');
    expect(log[turned + 2]).toMatch(/^drawImage\(img\(spray\.png\)/);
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
