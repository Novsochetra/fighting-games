import { afterEach, describe, expect, it } from 'vitest';
import {
  levelAt,
  loudestWeather,
  weatherAt,
  zonesHeard,
} from '../../../../src/audio/live/weather/levels.js';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';

const { zones } = MISSIONS[0];
const gameAt = (x, more = {}) => ({
  mode: 'play',
  missionIndex: 0,
  camera: { x: x - VIEW_WIDTH / 2 },
  stage: { zoneIndex: 0 },
  ...more,
});

afterEach(() => {
  zones.forEach((zone) => delete zone.ambience);
});

describe('how loud a weather sound is along a zone', () => {
  it('is one level throughout, or runs straight from point to point', () => {
    const coming = [
      [100, 0],
      [300, 0.8],
    ];

    expect(levelAt(0.4, 999)).toBe(0.4);
    expect(levelAt(undefined, 10)).toBe(0);
    expect([0, 100, 200, 300, 900].map((offset) => levelAt(coming, offset))).toEqual([
      0, 0, 0.4, 0.8, 0.8,
    ]);
  });

  it('knows the loudest a road ever gets', () => {
    const wet = [
      {
        ambience: {
          rain: [
            [0, 0.2],
            [90, 0.7],
          ],
        },
      },
      { ambience: { water: 0.3 } },
    ];

    expect(loudestWeather(wet)).toMatchObject({ rain: 0.7, water: 0.3, cave: 0, frogs: 0 });
  });
});

describe('the weather heard now', () => {
  it("is the zone's in the zone, and passes from one to the next along the road between", () => {
    zones[0].ambience = { rain: 1 };
    zones[1].ambience = { rain: 0.2, water: 0.6 };
    const road = zones[1].left - zones[0].right;
    const rainAt = (x) => weatherAt(gameAt(x)).rain;

    expect(rainAt(zones[0].left + 50)).toBe(1);
    expect(rainAt(zones[0].right + road / 2)).toBeCloseTo(0.6);
    expect(weatherAt(gameAt(zones[1].left + 9))).toMatchObject({ rain: 0.2, water: 0.6, cave: 0 });
  });

  it('passes over with the ride, not with the camera, which is there at once', () => {
    zones[0].ambience = { rain: 1 };
    zones[1].ambience = { cave: 1 };
    const exit = { phase: 'ride', kind: 'lift', time: 0, length: 200, brace: 0 };
    const riding = (time) =>
      weatherAt(gameAt(zones[1].left + 200, { stage: { zoneIndex: 0, exit: { ...exit, time } } }));

    expect(riding(0)).toMatchObject({ rain: 1, cave: 0 });
    expect(riding(100).cave).toBeCloseTo(0.5);
    expect(riding(200)).toMatchObject({ rain: 0, cave: 1 });
  });

  it('rises with a gust of the dry wind it is a bed for, and falls as it ends', () => {
    zones[0].ambience = { dryWind: 0.6 };
    zones[0].wind = { strength: -0.4, period: 300, gust: 100, warn: 60, cover: [] };
    const gustAt = (tickCount) => weatherAt(gameAt(zones[0].left, { tickCount })).gust;

    expect([10, 170, 220].map(gustAt)).toEqual([0, 0.5, 1]);
    expect(gustAt(295)).toBeCloseTo(0.2, 5);
    delete zones[0].wind;
  });

  it('is silent out of play, and on a road that names none', () => {
    expect(weatherAt(gameAt(zones[0].left))).toMatchObject({ rain: 0, water: 0, cave: 0 });

    zones[0].ambience = { rain: 1, thunder: 900 };
    for (const mode of ['pause', 'over', 'title', 'clear']) {
      expect(weatherAt(gameAt(zones[0].left, { mode }))).toMatchObject({ rain: 0, thunder: null });
    }

    expect(weatherAt(gameAt(zones[0].left)).thunder).toBe(900);
  });

  it('calls with the animals of the nearer zone, in play alone', () => {
    zones[0].ambience = { calls: { koel: 9 } };
    zones[1].ambience = { calls: { bell: 14 } };

    expect(weatherAt(gameAt(zones[0].left + 50)).calls).toEqual({ koel: 9 });
    expect(weatherAt(gameAt(zones[1].left + 9)).calls).toEqual({ bell: 14 });
    expect(weatherAt(gameAt(zones[0].left, { mode: 'pause' })).calls).toBeNull();
  });

  it('holds the last zone past its end', () => {
    const last = zones[zones.length - 1];

    expect(zonesHeard(gameAt(last.right + 500), zones)).toMatchObject({ from: last, share: 0 });
  });
});
