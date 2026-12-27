import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { BOAT_DECK_Y, BOAT_KINDS } from '../../../../src/data/boats.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawBoatLanes } from '../../../../src/render/scene/boat-lanes.js';
import { loadBoatSprites } from '../../../../src/render/scene/boats.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const loaders = { createImage: () => new FakeImage(), baseUrl: '' };
const boatSheets = loadBoatSprites(loaders);
const lakeSheets = loadLakeSprites(loaders);
const halo = { ready: true, image: { width: 48, height: 48, recordingId: () => 'img(halo)' } };
const lake = { from: 0, to: 900, level: 196, lake: true };

const boatOf = (kind, extra = {}) => ({
  kind,
  x: 120,
  y: BOAT_DECK_Y,
  width: BOAT_KINDS[kind].width,
  sailing: true,
  mooring: 800,
  ...extra,
});

function record(boats, wash, played = {}) {
  const { context, log } = createRecordingContext(null);
  const game = { tickCount: 0, boats, terrain: { water: [{ ...lake, wash }] }, ...played };
  drawBoatLanes(createPainter(context), { game, cameraX: 0, boatSheets, lakeSheets, halo });

  return log;
}

const drawn = (log, file) => log.filter((call) => call.startsWith(`drawImage(${file}`)).length;

describe('the lanes of the boats', () => {
  it("light the ferry's lamp, and leave a boat with none dark", () => {
    expect(drawn(record([boatOf('pdFerry')], 'silt'), 'img(halo)')).toBe(1);
    expect(drawn(record([boatOf('ferry')]), 'img(halo)')).toBe(0);
  });

  it('throw no wave at the bow of a boat hauled on a rope', () => {
    expect(drawn(record([boatOf('pdFerry')], 'silt'), 'img(pd-spray-curl.png)')).toBe(0);
    expect(drawn(record([boatOf('ferry')]), 'img(spray.png)')).toBe(1);
  });

  it('throw up silt on a flood, and cut every hull off at the water nothing is seen through', () => {
    const raider = boatOf('pdPunt', { raiders: [], side: -1, state: 'racing' });
    const log = record([raider], 'silt');
    const hull = log.findIndex(
      (call, i) => call.startsWith('drawImage(img(pd-punt-canal.png)') && log[i - 1] === 'clip()',
    );

    expect(drawn(log, 'img(pd-spray-curl.png)')).toBe(1);
    expect(hull).toBeGreaterThan(-1);
    expect(log).toContain(`fillStyle=${FX_COLORS.siltFoam}`);
  });

  it("draws the raiders' rafts of a gallop row by row, the farthest first", () => {
    const { context, log } = createRecordingContext(null);
    const rafts = [180, 170].map((y, i) => ({
      ...boatOf('pdPunt', { raiders: [], side: -1, state: 'racing' }),
      ...{ x: 60 + i * 90, y },
    }));
    const game = {
      tickCount: 0,
      boats: rafts,
      terrain: { water: [lake] },
      gallop: { mode: 'near' },
    };
    drawBoatLanes(createPainter(context), { game, cameraX: 0, boatSheets, lakeSheets, halo });
    const hulls = log.filter((call) => call.startsWith('drawImage(img(pd-punt-canal.png)'));
    const rows = hulls.map((call) => Number(call.match(/,(\d+)\)$/)[1]));

    expect(new Set(rows).size).toBeGreaterThan(1);
    expect(rows[0]).toBeLessThan(rows[rows.length - 1]);
  });

  // Bug: the last zone done, the stage counts one more, and the picture stopped with an error.
  it('are drawn after the last zone of a mission too', () => {
    const missionIndex = MISSIONS.length - 1;
    const stage = { zoneIndex: MISSIONS[missionIndex].zones.length };

    expect(record([boatOf('ferry')], undefined, { missionIndex, stage })).toEqual(
      record([boatOf('ferry')]),
    );
  });
});
