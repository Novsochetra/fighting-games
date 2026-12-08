import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { BOKOR_RIDES } from '../../../src/data/backdrops/bokor-rides.js';
import { BOKOR } from '../../../src/data/backdrops/bokor.js';
import { CELLAR_GLOW, ROOF_GLOW } from '../../../src/data/backdrops/bokor-lights.js';
import { BOKOR_SCENES } from '../../../src/data/backdrops/bokor-scenes.js';
import { ROOF_TERRACE } from '../../../src/data/missions/specs/18-bokor-roof.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/bokor/', import.meta.url));
const hasPicture = (name) => existsSync(`${folder}${name}.png`);
const { cableCar, ballroomFall, goodsLift } = BOKOR_RIDES;

describe("Bokor's rides", () => {
  it('draws the cable car cloud in the stage soft fog, never in round puffs', () => {
    const names = cableCar.shaft.layers.map(({ name }) => name);

    expect(names).not.toContain('ride-cloud');
    expect(names).toContain('ride-fog-band');
  });

  it('rides a floor of cloud 24 px under the car deck, sinking with it and drifting left', () => {
    const floor = cableCar.shaft.layers.find(({ name }) => name === 'ride-fog-floor');
    const travel = 216 + cableCar.shaft.height;
    const top = (progress) => Math.round(progress * travel * floor.parallax) - floor.from - 112;
    const deck = (progress) => 112 + 72 * progress;

    expect(floor.front).toBe(true);
    expect(floor.drift).toBeLessThan(0);
    [0, 0.5, 1].forEach((progress) => expect(top(progress) - deck(progress)).toBeCloseTo(24, 0));
  });

  it("thickens the cloud as the Heath's rock comes down, its lantern still showing", () => {
    const thick = cableCar.shaft.layers.filter(({ fade, front }) => front && fade?.[0] === 0.6);
    const shown = ([inFrom, inTo, outFrom, outTo], progress) =>
      Math.min(
        Math.min(1, Math.max(0, (progress - inFrom) / (inTo - inFrom))),
        Math.min(1, Math.max(0, (outTo - progress) / (outTo - outFrom))),
      );

    expect(thick.length).toBeGreaterThanOrEqual(8);
    thick.forEach(({ fade }) => {
      expect(shown(fade, 0.67)).toBeGreaterThan(0.6);
      [0.6, 0.65, 0.67, 0.7, 0.74].forEach((at) => expect(shown(fade, at)).toBeLessThan(0.8));
    });
  });

  it("lights the car's lantern strongest inside the white-out, its cable running on through it", () => {
    const frames = cableCar.carrier.frames;

    expect(frames.map(({ at }) => at)).toEqual([...frames.map(({ at }) => at)].sort());
    expect(frames.map(({ name }) => name)).toEqual([
      'cable-car-glow-weak',
      'cable-car-glow-strong',
      'cable-car-glow-strong-through',
      'cable-car-glow-weak',
      'cable-car-arrived',
    ]);
  });

  it('drops the heroes through a ragged hole of its own, not lit from above all the way', () => {
    expect(ballroomFall).toMatchObject({ holeAlone: true, holeLight: false, holeRise: 8 });
    expect(ballroomFall.shaft.layers.map(({ name }) => name)).toContain('ride-bats');
  });

  it('brings the goods lift up through an opening in the roof, its lantern lit', () => {
    expect(goodsLift.opening).toEqual({ shaft: 'lift-opening-shaft', curb: 'lift-opening-curb' });
    expect(goodsLift.carrier.frames).toEqual([{ at: 0, name: 'goods-lift-glow' }]);
    expect(goodsLift.ambient.every(({ during }) => during.length === 2)).toBe(true);
  });

  it("sinks the road's hut and ferns with the road on the cable car, so none hangs over the sea", () => {
    const layer = (name) => BOKOR_SCENES.road.layers.find((each) => each.name === name);

    expect(layer('road-mid').ride).toBe(false);
    expect(layer('road-near').ride).toBe(false);
    expect(layer('road-far').ride).toBeUndefined();
    expect(cableCar.carryLayers).toBe(true);
  });

  it('has every painted light and fog piece it names', () => {
    expect(BOKOR.fx).toContain('tide-wisp-3');
    expect(BOKOR.fx.filter((name) => !hasPicture(`fx/${name}`))).toEqual([]);
  });

  it('has every picture its rides name', () => {
    const names = Object.values(BOKOR_RIDES).flatMap((ride) => [
      ride.carrier.name,
      ...(ride.carrier.frames ?? []).map(({ name }) => name),
      ...ride.shaft.layers.map(({ name }) => name),
      ride.hole,
      ride.holeShaft,
      ...Object.values(ride.opening ?? {}),
    ]);

    expect(names.filter(Boolean).filter((name) => !hasPicture(name))).toEqual([]);
  });
});

describe("Bokor's light in the Cellars and on the roof", () => {
  it('lays three daylight cones, each twice so it reads against the brick', () => {
    const cones = CELLAR_GLOW.lights.filter(({ name }) => name.startsWith('shaft-day-'));

    expect(cones).toHaveLength(6);
    expect(cones.every(({ name }) => hasPicture(`fx/${name}`))).toBe(true);
  });

  it("lays only a faint round halo on the roof well's floor, no box of light", () => {
    const [halo] = ROOF_GLOW.lights;

    expect(ROOF_GLOW.lights).toHaveLength(1);
    expect(halo).toMatchObject({ name: 'halo-amber', alpha: 0.2 });
    expect(halo.width).toBe(halo.height);
  });

  it("raises a plinth under the roof's chimney, a step up from the first base", () => {
    const rises = ROOF_TERRACE.ground.map(([, rise]) => rise);

    expect(Math.max(...rises)).toBe(32);
    expect(ROOF_TERRACE.platforms.find(({ kind }) => kind === 'tile').top).toBe(64);
  });
});
