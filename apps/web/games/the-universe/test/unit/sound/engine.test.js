import { describe, expect, it } from 'vitest';
import { SHIP_CUE_SPANS_MS, SHIP_LOOP_SPANS_MS } from '../../../src/data/sounds.js';
import { createGearbox, engineLevels, engineRates } from '../../../src/sound/engine.js';

const COASTING = { mode: 'ship', drive: 0.12, rush: 0, lift: 0, isShipShown: true };
const levels = (changes) => engineLevels({ ...COASTING, ...changes });
const isSilent = (heard) => Object.values(heard).every((level) => level === 0);

describe('the engine of the ship', () => {
  it('hums at rest and roars under thrust', () => {
    const rest = levels({});
    const thrust = levels({ drive: 1 });

    expect(rest.idle).toBeGreaterThan(rest.burn);
    expect(thrust.burn).toBeGreaterThan(rest.burn * 5);
    expect(thrust.idle).toBeLessThan(rest.idle);
  });

  it('roars brighter on boost and at top speed, and blows as it lifts', () => {
    expect(levels({}).rush).toBe(0);
    expect(levels({ rush: 1 }).rush).toBeGreaterThan(0);
    expect(levels({ drive: 0.55 }).rush).toBe(0);
    expect(levels({ drive: 1 }).rush).toBeGreaterThan(0);
    expect(levels({}).hover).toBe(0);
    expect(levels({ mode: 'flight', lift: 1 }).hover).toBeGreaterThan(0);
  });

  it('is heard only where the ship is flown and seen', () => {
    expect(isSilent(levels({ mode: 'orbit' }))).toBe(true);
    expect(isSilent(levels({ mode: 'ground' }))).toBe(true);
    expect(isSilent(levels({ isShipShown: false }))).toBe(true);
    expect(isSilent(levels({ mode: 'flight', isShipShown: false }))).toBe(false);
  });

  it('is softer on the star map', () => {
    expect(levels({ mode: 'map', drive: 1 }).burn).toBeLessThan(levels({ drive: 1 }).burn);
  });

  it('stays between silent and full', () => {
    const all = Object.values(levels({ drive: 9, rush: 9, lift: 9 }));

    expect(all.every((level) => level >= 0 && level <= 1)).toBe(true);
  });

  it('burns fiercer the harder it is pushed, and has an end to it', () => {
    const [coast, thrust, boost] = [0.12, 0.55, 1].map((drive) => engineRates({ drive }));

    expect(thrust.burn).toBeGreaterThan(coast.burn);
    expect(boost.burn).toBeGreaterThan(thrust.burn);
    expect(engineRates({ drive: 9, rush: 9 })).toEqual(engineRates({ drive: 1, rush: 1 }));
  });

  it('has a loop in the sound file for each level', () => {
    expect(Object.keys(levels({}))).toEqual(Object.keys(SHIP_LOOP_SPANS_MS));
  });
});

describe('the gears of the ship', () => {
  const drivenBy = (scenes, dt = 1) => {
    const gearbox = createGearbox();

    return scenes.map((scene) => gearbox.shift({ ...COASTING, ...scene }, dt));
  };

  it('kick as the throttle opens, and again only after it closed', () => {
    const drives = [0.1, 0.5, 0.6, 0.4, 0.5, 0.1, 0.5].map((drive) => ({ drive }));

    expect(drivenBy(drives)).toEqual([[], ['surge'], [], [], [], [], ['surge']]);
  });

  it('leap into top speed once, though the speed trembles', () => {
    const rushes = [0, 0.7, 0.5, 0.7, 0.3, 0.9].map((rush) => ({ rush }));

    expect(drivenBy(rushes).flat()).toEqual(['leap']);
  });

  it('rest between two leaps, as a trip slows at each edge of a system', () => {
    const trip = [0, 1, 0, 1, 0, 1].map((rush) => ({ rush }));

    expect(drivenBy(trip, 2).flat()).toEqual(['leap']);
    expect(drivenBy(trip, 8).flat()).toEqual(['leap', 'leap', 'leap']);
  });

  it('go on from the ship to the map, and are quiet as the player comes in at speed', () => {
    expect(drivenBy([{ drive: 0.1 }, { mode: 'map', drive: 0.7 }]).flat()).toEqual(['surge']);
    expect(
      drivenBy([
        { mode: 'warp', drive: 1 },
        { drive: 1, rush: 1 },
      ]).flat(),
    ).toEqual([]);
  });

  it('are in the sound file', () => {
    const [, cues] = drivenBy([{}, { drive: 1, rush: 1 }]);

    expect(cues.filter((name) => !SHIP_CUE_SPANS_MS[name])).toEqual([]);
    expect(cues).toHaveLength(2);
  });
});
