import { describe, expect, it } from 'vitest';
import {
  flicker,
  lampsOn,
  lampStrength,
  POOLS,
} from '../../../../../src/render/scene/eclipse/lamps.js';
import { burnsFor, lightLamp } from '../../../../../src/render/scene/eclipse/passed-lamps.js';
import { FLOOR, litRoad } from '../../../../support/lit-road.js';

const piece = (art) => ({ art, left: 100, top: FLOOR - 40 });

describe('the lamps of a road', () => {
  it('finds every piece of dressing with flames, one pool for all of them', () => {
    const placed = [
      piece({
        lit: [
          [4, 6],
          [8, 10],
        ],
      }),
      piece({ lit: [[4, 6]], pool: 'large' }),
      piece({}),
    ];
    const lamps = lampsOn(litRoad({ placed }));

    expect(lamps.map(({ x, y, radius }) => [x, y, radius])).toEqual([
      [106, FLOOR - 32, POOLS.small],
      [104, FLOOR - 34, POOLS.large],
    ]);
  });

  it('leaves out a piece that has no flame, and takes the lamps of the zone’s own list', () => {
    const placed = [piece({ lit: [] })];
    const lights = [{ kind: 'pool', x: 50, y: 90, size: 'large' }, { kind: 'cone' }];
    const [lamp, ...rest] = lampsOn(litRoad({ placed, lights }));

    expect(rest).toEqual([]);
    expect(lamp).toMatchObject({ x: 50, y: 90, radius: POOLS.large, color: 'lamp', passed: false });
  });

  it('lays a second pool on a floor its light reaches, and none on one too far under it', () => {
    const lights = [10, 60, 140].map((rise) => ({ kind: 'pool', x: 50, y: FLOOR - rise }));
    const lamps = lampsOn(litRoad({ lights }));

    expect(lamps.map(({ floor }) => floor?.drop ?? null)).toEqual([10, 60, null]);
  });

  it('gathers them once, and again only as more of the road is laid', () => {
    const scene = litRoad({ placed: [piece({ lit: [[4, 6]] })] });

    expect(lampsOn(scene)).toBe(lampsOn(scene));
  });

  it('flickers slowly and little, never out', () => {
    const strengths = Array.from({ length: 400 }, (_, tick) => flicker({ x: 30 }, tick));

    expect(Math.min(...strengths)).toBeGreaterThan(0.7);
    expect(Math.max(...strengths)).toBeLessThanOrEqual(1.01);
    expect(new Set(strengths).size).toBeLessThan(8);
  });
});

describe('lamps that are lit as the heroes pass', () => {
  const hero = (x) => ({ side: 'player', x });
  const lamp = { x: 500, passed: true };

  it('stays dark till the first of them is near, then catches and burns on behind them', () => {
    const game = { tickCount: 0, fighters: [hero(300)] };
    expect(lampStrength(lamp, game)).toBe(0);

    game.fighters[0].x = 440;
    const caught = Array.from({ length: 60 }, (_, i) => {
      game.tickCount = 10 + i;

      return lightLamp(lamp, game);
    });
    expect(Math.min(...caught)).toBeLessThan(0.4);
    expect(caught[59]).toBe(1);

    game.fighters[0].x = 900;
    expect(lightLamp(lamp, game)).toBe(1);
  });

  it('lights one after another along the road', () => {
    const game = { tickCount: 0, fighters: [hero(440)] };
    const lamps = [500, 580, 660].map((x) => ({ x, passed: true }));
    lamps.forEach((each) => lightLamp(each, game));
    game.tickCount = 60;

    expect(lamps.map((each) => lightLamp(each, game))).toEqual([1, 0, 0]);
  });

  it('is out again for a new run at the road’s start', () => {
    const game = { tickCount: 100, fighters: [hero(480)] };
    lightLamp(lamp, game);
    game.fighters[0].x = 20;

    expect(lightLamp(lamp, game)).toBe(0);
  });

  it('shows the flame of a piece as its light does', () => {
    const waiting = { art: { lit: [[4, 4]], wakes: 'passed' }, left: 496, top: 100 };
    const game = { tickCount: 0, fighters: [hero(100)] };
    expect(burnsFor(game)(waiting)).toBe(false);

    game.fighters[0].x = 490;
    burnsFor(game)(waiting);
    game.tickCount = 90;
    expect(burnsFor(game)(waiting)).toBe(true);
  });
});
