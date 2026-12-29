import { describe, expect, it } from 'vitest';
import {
  drawHoistDown,
  dustCell,
  fallenRows,
  gaveWay,
} from '../../../../src/render/ride/hoist-drops.js';

const DROPS = { after: 34, creaks: 26, rows: 300, dust: 'smoke' };
const COMES = 118;
const piece = (width, height) => ({ ready: true, image: { width, height } });
const [well, lip, platform] = [piece(200, 64), piece(200, 64), piece(128, 100)];
const smoke = piece(1536, 384);
const art = {
  carrier: { drops: DROPS, top: 87, ropeTop: 58, picture: platform, lip, frames: [] },
  opening: { shaft: well },
};
const spot = { x: 0, width: 128, floor: 152 };

// `into` is how many ticks of the boss's coming have gone
const gameWith = ({ into = null, waveIndex = 0, spawnQueue = [] } = {}) => ({
  tickCount: 0,
  stage: { waveIndex, spawnQueue },
  boss: into === null ? null : { def: { surfaces: { ticks: COMES } }, surfacing: COMES - into },
});

function drawn(game, given = art) {
  const images = [];
  const context = {
    drawImage: (image, ...box) => images.push([image, box.at(box.length > 4 ? -3 : 1)]),
  };
  const look = { game, art: given, spot, halo: null, fx: { smoke }, colors: {} };
  const handled = drawHoistDown({ context }, look);

  return { handled, images };
}

describe('the hoist that carried the heroes up to the towers', () => {
  it('hangs in its well behind the paving till the boss comes and shakes it loose', () => {
    for (const game of [
      gameWith({ waveIndex: -1 }),
      gameWith({ spawnQueue: [{}] }),
      gameWith({ into: DROPS.after - 1 }),
    ]) {
      expect(gaveWay(game, DROPS)).toBeLessThan(0);
      expect(fallenRows(gaveWay(game, DROPS), DROPS)).toBe(0);
      expect(drawn(game).images).toEqual([
        [well.image, spot.floor],
        [platform.image, spot.floor - art.carrier.top],
        [lip.image, spot.floor],
      ]);
    }
  });

  it('slips a little, then falls faster and faster till its well is empty', () => {
    const rows = [0, 20, 30, 40, 50].map((time) => fallenRows(time, DROPS));

    expect(rows[1]).toBeLessThan(4);
    expect(rows[3] - rows[2]).toBeGreaterThan(rows[2] - rows[1]);
    expect(rows[4] - rows[3]).toBeGreaterThan(rows[3] - rows[2]);
    expect(fallenRows(COMES - DROPS.after, DROPS)).toBeGreaterThan(DROPS.rows);
  });

  it('is gone for the fight and after it, and only its well is left', () => {
    for (const game of [gameWith({ into: COMES + 40 }), gameWith()]) {
      const { handled, images } = drawn(game);

      expect(handled).toBe(true);
      expect(images.map(([image]) => image)).toEqual([well.image, lip.image]);
    }
  });

  it('sends up dust that grows, thins out and is over, behind the edge of the paving', () => {
    expect(dustCell(-1)).toBeNull();
    expect(dustCell(0)).toEqual([0, 0]);
    expect(dustCell(3 * 8)).toEqual([0, 2]);
    expect(dustCell(3 * 20)).toBeNull();

    const { images } = drawn(gameWith({ into: DROPS.after + DROPS.creaks + 20 }));
    expect(images.map(([image]) => image)).toEqual([
      well.image,
      platform.image,
      smoke.image,
      lip.image,
    ]);
  });

  it('leaves every other carrier where it set the heroes down', () => {
    expect(drawn(gameWith(), { carrier: {} })).toEqual({ handled: false, images: [] });
    expect(drawn(gameWith(), null).handled).toBe(false);
  });
});
