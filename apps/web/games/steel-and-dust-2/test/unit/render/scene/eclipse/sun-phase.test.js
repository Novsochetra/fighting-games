import { describe, expect, it } from 'vitest';
import { BANTEAY_CHHMAR_ECLIPSE as BACKDROP } from '../../../../../src/data/backdrops/banteay-chhmar-eclipse.js';
import {
  biteAcross,
  biteOf,
  returnPhase,
  roadPhase,
  sunPhase,
} from '../../../../../src/render/scene/eclipse/sun-phase.js';
import { bringBackSun, moveSun, setSunStep, SUN_STEPS } from '../../../../../src/sim/stage/sun.js';

const RETURN_TICKS = 600;
const { eclipse: ECLIPSE } = BACKDROP;
const SCENES = Object.keys(ECLIPSE.zones);
const WIDTHS = [1152, 1152, 1152, 1536, 1152, 1152, 384];

// the seven zones as direction.md sets them on the road, 300 px of road between two of them
const ZONES = SCENES.reduce((zones, scene, i) => {
  const left = i ? zones[i - 1].right + 300 : 300;

  return [...zones, { scene, left, right: left + WIDTHS[i] }];
}, []);
const phaseAt = (cameraX, ride) => roadPhase(ZONES, ECLIPSE.zones, { cameraX, ...ride });
const END = ZONES[6].left;

describe('the phase of the sun along the road', () => {
  it('goes from a whole sun to none, never back and never in a jump', () => {
    const phases = Array.from({ length: END + 1 }, (_, cameraX) => phaseAt(cameraX));
    const steps = phases.slice(1).map((phase, i) => phase - phases[i]);

    expect(phases[0]).toBe(0);
    expect(phases[END]).toBe(1);
    expect(Math.min(...steps)).toBeGreaterThanOrEqual(0);
    expect(Math.max(...steps)).toBeLessThan(0.001);
  });

  it('is whole over the first part of the dry lake, as a zone may ask', () => {
    expect(phaseAt(300 + 0.4 * 768)).toBe(0);
    expect(phaseAt(300 + 768)).toBeCloseTo(0.22);
    expect(biteAcross({ bite: [0, 0.4], after: 0.5 }, 0.75)).toBeCloseTo(0.2);
  });

  it('goes on over a ride from the zone left to the zone ahead', () => {
    const [gallery, yard] = [3, 4];
    const looks = ECLIPSE.zones;
    const ride = (time) => ({
      ride: { kind: 'lift', length: 240, brace: 0, time },
      zoneIndex: gallery,
    });

    expect(phaseAt(0, ride(0))).toBe(looks.gallery.bite[1]);
    expect(phaseAt(0, ride(240))).toBe(looks.yard.bite[0]);
    expect(phaseAt(ZONES[yard].left)).toBe(looks.yard.bite[0]);
  });
});

const gameAt = (tickCount, stage = {}) => ({ tickCount, lootTime: 0, clearTime: 0, stage });
const sceneOf = (game, cameraX = END) => ({
  game,
  mission: { zones: ZONES },
  backdrop: { eclipse: ECLIPSE },
  cameraX,
});

describe('the sun a boss moves', () => {
  it('leaves the road its own until it is moved', () => {
    expect(sunPhase(sceneOf(gameAt(0), 0))).toBe(0);
    expect(sunPhase(sceneOf(gameAt(0)))).toBe(1);
  });

  it('slides from step to step, a stroke of a gong giving one back', () => {
    const game = gameAt(100);
    moveSun(game, SUN_STEPS[2]);
    expect(sunPhase(sceneOf(game))).toBe(1);

    game.tickCount = 200;
    expect(sunPhase(sceneOf(game))).toBeCloseTo(SUN_STEPS[2]);

    setSunStep(game, 3);
    game.tickCount = 220;
    expect(sunPhase(sceneOf(game))).toBeCloseTo((SUN_STEPS[2] + SUN_STEPS[3]) / 2);

    game.tickCount = 400;
    expect(sunPhase(sceneOf(game))).toBe(SUN_STEPS[3]);
  });

  it('comes back on the other side, one bead first, and stays', () => {
    const game = gameAt(1000);
    bringBackSun(game);
    game.tickCount = 1020;
    expect(sunPhase(sceneOf(game))).toBe(1);

    game.tickCount = 1000 + 100;
    bringBackSun(game);
    expect(biteOf(sunPhase(sceneOf(game)))).toBeCloseTo(0.967, 2);

    game.tickCount = 1000 + RETURN_TICKS;
    expect(sunPhase(sceneOf(game))).toBe(2);
    expect(returnPhase(99999)).toBe(2);
  });

  it('comes back by itself once the fight is over, where nobody calls it', () => {
    const game = { ...gameAt(500), lootTime: 1 };
    expect(sunPhase(sceneOf(game))).toBe(1);

    game.tickCount = 500 + RETURN_TICKS;
    expect(sunPhase(sceneOf(game))).toBe(2);
  });
});
