import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { GALLERY_AIR } from '../../../src/data/backdrops/preah-khan-gallery-air.js';
import { MISSIONS, MISSION_SPECS } from '../../../src/data/missions/index.js';
import { PLUG_CHUNKS, ROOF_BREAKS } from '../../../src/data/stone-breaks.js';
import { chunkAt } from '../../../src/render/scene/breaking/chunk-paths.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const PICTURES = new URL('../../../assets/backdrops/preah-khan/gallery/', import.meta.url);

const at = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
const isGalleries = ({ label }) => label === 'The Fallen Galleries';
const spec = MISSION_SPECS[at].zones.find(isGalleries);
const { left } = MISSIONS[at].zones.find(isGalleries);

const floorAt = (x) => groundAt(MISSIONS[at].terrain, left + x);

const HALF_A_STONE = 6;

const lowestPainted = ({ height, alpha }, x) =>
  Array.from({ length: height }, (_, up) => height - 1 - up).find((y) => alpha(x, y) > 0);
const highestPainted = ({ height, alpha }, x) =>
  Array.from({ length: height }, (_, y) => y).find((y) => alpha(x, y) > 0);

const range = (from, to) => Array.from({ length: to - from }, (_, i) => from + i);

const pieceNamed = (wanted) => spec.dress.find(([, name]) => name === wanted);

describe('the Fallen Galleries, as their numbers and their pictures say', () => {
  it('stand on pictures alone, no carved wall behind them', () => {
    expect(spec.backs.filter(([, , , , texture]) => texture)).toEqual([]);
  });

  it('leave the sun in the open door of the court at its last fight', () => {
    const { lockAt } = spec.waves.at(-1);
    const [middle, , , raise] = pieceNamed('fig-door');
    const door = readPngAlpha(new URL('fig-door.png', PICTURES));
    const { x: sun, parallax } = GALLERY_AIR.flatMap(({ lights = [] }) => lights).find(
      ({ name }) => name === 'door-sun',
    );
    const core = lockAt + sun - Math.round(lockAt * parallax) - middle + door.width / 2;
    const top = floorAt(middle) - raise - door.height;
    const before = range(core - 7, core + 7).flatMap((x) =>
      range(80, 111).filter((row) => door.alpha(x, row - top) > 0),
    );

    expect(before).toEqual([]);
  });

  it("perch the myna on the arm of the raiders' second hoist", () => {
    const [spot, , raise] = pieceNamed('myna-rest');
    const [{ at: post }] = spec.timberProps;
    const hoist = readPngAlpha(new URL('hoist-loaded.png', PICTURES));
    const arm = highestPainted(hoist, spot - post + hoist.width / 2);

    expect(Math.abs(floorAt(spot) - raise - (floorAt(post) - hoist.height + arm))).toBeLessThan(3);
  });

  it('keep what is left of the plug on the hall it falls into, whole stones, none past the lip', () => {
    const [{ at: plug }] = spec.fallingBlocks;
    const lying = PLUG_CHUNKS.map(
      (chunk) => plug + chunkAt(chunk, { age: 600, drop: -chunk.foot }).dx,
    );
    const past = lying.filter((x) => floorAt(x + HALF_A_STONE) !== floorAt(plug));

    expect(past).toEqual([]);
  });

  it('let no stone of a roof come to rest on the pedestal in the split', () => {
    const [middle] = pieceNamed('split-seat');
    const { width } = readPngAlpha(new URL('split-seat.png', PICTURES));
    const lying = spec.fallingPlanks.flatMap(([slab, rise, , look]) =>
      ROOF_BREAKS[look]
        .filter(({ off }) => !off)
        .map((chunk) => slab + chunkAt(chunk, { age: 600, drop: rise - chunk.foot }).dx),
    );

    expect(lying.length).toBeGreaterThan(4);
    expect(lying.filter((x) => Math.abs(x - middle) < width / 2 + HALF_A_STONE)).toEqual([]);
  });

  it('stop a rising head where the picture of the vault does', () => {
    const [from, , raise] = spec.dress.find(([, name]) => name === 'vault');
    const picture = readPngAlpha(new URL('vault.png', PICTURES));
    const top = floorAt(from) - raise - picture.height;

    expect(spec.blocks.length).toBeGreaterThan(4);
    for (const [start, end, , underside] of spec.blocks) {
      const columns = Array.from({ length: end - start }, (_, i) => start - from + i);
      const seen = columns.map((x) => top + lowestPainted(picture, x) + 1);
      const missed = seen.map((row) => Math.abs(row - (GROUND_Y - underside)));

      expect(Math.min(...missed), `over ${start} to ${end}`).toBeLessThanOrEqual(2);
    }
  });

  it('lay no wash on their stones: what is painted is what is seen', () => {
    expect(spec.lights.filter(({ kind }) => kind !== 'glow')).toEqual([]);
  });
});
