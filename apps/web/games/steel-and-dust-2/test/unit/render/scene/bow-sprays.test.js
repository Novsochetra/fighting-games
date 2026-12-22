import { describe, expect, it } from 'vitest';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawBowSprays } from '../../../../src/render/scene/bow-sprays.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { launchRaiderBoat } from '../../../../src/sim/hazards/raider-boat-launch.js';
import { FakeImage } from '../../../support/fake-image.js';
import { convoyOf, createChaseGame } from '../../../support/lake-game.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });

function record(game, raiders = false) {
  const { context, log } = createRecordingContext(null);
  drawBowSprays(createPainter(context), { game, sheets, cameraX: game.camera.x, raiders });

  return log;
}

const sprays = (log) => log.filter((line) => line.startsWith('drawImage(img(spray.png)')).length;
const alphaOfFirstSpray = (log) =>
  Number(
    log
      .slice(
        0,
        log.findIndex((line) => line.includes('spray.png')),
      )
      .findLast((line) => line.startsWith('globalAlpha='))
      .split('=')[1],
  );

describe("a boat's bow spray", () => {
  it('is turned against its painting and set back from the stem, so it curls ahead', () => {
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

  it('is thrown at the boats under way, not at boats still moored', () => {
    const { game } = createChaseGame();
    expect(sprays(record(game))).toBeGreaterThan(0);

    game.boats.forEach((boat) => Object.assign(boat, { sailing: false }));
    expect(record(game)).toEqual([]);
  });

  it('thins out as the bow nears a pier, gone before it would reach its deck', () => {
    const { game } = createChaseGame();
    const lake = game.terrain.water.find((span) => span.lake);
    const [lead] = convoyOf(game).slice(-1);
    game.boats = [lead];
    game.tickCount = 0;
    lead.mooring = lake.to;
    // the spray's right edge is this far ahead of the hull's: the stem's 14, less the 30 it is set
    // back, and the turned frame's width past its anchor
    const ahead = 14 - 30 + LAKE_SPRITES.spray.anchorX + 1;
    const sprayAt = (room) => {
      lead.x = lake.to - 20 - room - lead.width - ahead;
      game.camera.x = lead.x - 100;

      return record(game);
    };

    expect(alphaOfFirstSpray(sprayAt(100))).toBe(0.8);
    expect(alphaOfFirstSpray(sprayAt(12))).toBeCloseTo(0.4);
    expect(alphaOfFirstSpray(sprayAt(-4))).toBe(0);
    expect(sprayAt(12)).not.toContain('clip()');
  });

  it("draws only its own lane's: the raiders' with their boats, the convoy's with its hulls", () => {
    const { game } = createChaseGame();
    launchRaiderBoat(game, { kind: 'grunt', side: 1 });
    game.boats.at(-1).x = game.camera.x + 200;

    expect(sprays(record(game, true))).toBe(1);
    expect(sprays(record(game, false))).toBeGreaterThan(0);
    expect(record(game, false).join()).toBe(
      record({ ...game, boats: convoyOf(game) }, false).join(),
    );
  });

  it('is not thrown by a raft on its rope or a canoe', () => {
    const { game } = createChaseGame();
    game.boats.forEach((boat) => Object.assign(boat, { kind: 'spRaft' }));

    expect(record(game)).toEqual([]);
  });
});
