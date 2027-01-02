import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawExits } from '../../../../src/render/ride/exits.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

describe('a lift that has set its heroes down', () => {
  const mission = MISSIONS.find((one) => one.theme === 'banteaySreiDawn');
  const hoist = mission.zones.findIndex((zone) => zone.exit?.kind === 'lift');
  const picture = { ready: true, image: { width: 58, height: 82 } };
  const deckAt = (restSway, tickCount) => {
    const { context, log } = createRecordingContext(null);
    const game = {
      terrain: mission.terrain,
      tickCount,
      stage: { zoneIndex: hoist + 1, exit: null },
      missionIndex: mission.index,
    };
    const carrier = { picture, frames: [], restSway };
    const { x, shift } = mission.zones[hoist].exit;
    const backdrop = { rides: { sdHoist: { openAir: true, carrier } } };
    drawExits(createPainter(context), { game, mission, backdrop, cameraX: x + shift - 100 });
    const [, left] = log.find((entry) => entry.startsWith('drawImage(')).match(/, ?(-?[\d.]+),/);

    return Number(left);
  };

  it('hangs in the wind by a whole pixel where it says so, and still where it does not', () => {
    const sway = { amount: 1, period: 100 };
    const still = deckAt(undefined, 25);

    expect(deckAt(sway, 0)).toBe(still);
    expect(deckAt(sway, 25)).toBe(still + 1);
    expect(deckAt(sway, 75)).toBe(still - 1);
  });
});

describe('a lift that carries on from the zone it lands in', () => {
  const road = MISSIONS.find((one) => one.theme === 'samborPreiKuk');
  const first = road.zones.findIndex((zone) => zone.exit?.carriesOn);
  const src = 'assets/backdrops/sambor-prei-kuk/sp-hoist.png';
  const picture = { image: Object.assign(new FakeImage(), { src }), ready: true };
  const carrier = { picture, frames: [], top: 0 };
  const art = { brickHoistLow: { carrier }, brickHoist: { carrier } };

  function hoistsDrawn(zoneIndex, atZone) {
    const { context, log } = createRecordingContext(null);
    const stage = { zoneIndex, exit: null };
    const game = { terrain: road.terrain, tickCount: 0, stage, missionIndex: road.index };
    const cameraX = road.zones[atZone].exit.x - 100;
    drawExits(createPainter(context), { game, mission: road, backdrop: { rides: art }, cameraX });

    return log.filter((call) => call.startsWith('drawImage(img(sp-hoist.png)')).length;
  }

  it('stands at its own zone, and never at the next before it has come there', () => {
    expect(hoistsDrawn(first, first)).toBe(1);
    expect(hoistsDrawn(first, first + 1)).toBe(0);
  });

  it('is one hoist there, not two, and rests at the top once it has gone all the way', () => {
    expect(hoistsDrawn(first + 1, first + 1)).toBe(1);
    expect(hoistsDrawn(first + 2, first + 1)).toBe(0);
  });
});

describe('a floor that breaks into pieces of its own', () => {
  const road = MISSIONS.find((one) => one.theme === 'samborPreiKuk');
  const index = road.zones.findIndex((zone) => zone.exit?.art === 'figFall');
  const { exit } = road.zones[index];
  const pictured = (name) => {
    const src = `assets/backdrops/sambor-prei-kuk/${name}`;

    return { image: Object.assign(new FakeImage(), { src }), ready: true };
  };
  const piece = { picture: pictured('fall-floor-1.png'), x: -10, rise: 2 };
  const breaks = {
    pieces: [{ ...piece, from: 0.2, sinks: 6, tilt: 0, falls: 1 }],
    puffs: [],
  };
  const art = { breaks, hole: pictured('fall-hole.png'), holeRise: 8, carrier: { frames: [] } };

  function drawnOf(name, ride) {
    const { context, log } = createRecordingContext(null);
    const stage = { zoneIndex: index, exit: ride };
    const hero = { x: exit.x + exit.shift, side: 'player' };
    const game = {
      ...{ terrain: road.terrain, tickCount: 0, stage, missionIndex: road.index },
      ...{ player: hero, fighters: [hero] },
    };
    const backdrop = { rides: { figFall: art } };
    drawExits(createPainter(context), { game, mission: road, backdrop, cameraX: exit.x - 100 });

    return log.filter((call) => call.startsWith(`drawImage(img(${name})`)).length;
  }

  const riding = (time) => ({
    ...{ phase: 'ride', time, brace: exit.brace },
    carrier: { x: exit.x + exit.shift },
  });

  it('lies there whole, gives over its hole, and is handed to the ride once it drops', () => {
    expect([drawnOf('fall-floor-1.png', null), drawnOf('fall-hole.png', null)]).toEqual([1, 0]);

    const giving = riding(exit.brace - 1);
    expect([drawnOf('fall-floor-1.png', giving), drawnOf('fall-hole.png', giving)]).toEqual([1, 1]);

    const dropped = riding(exit.brace + 1);
    expect([drawnOf('fall-floor-1.png', dropped), drawnOf('fall-hole.png', dropped)]).toEqual([
      0, 1,
    ]);
  });
});

describe('a cradle whose flame flickers, hoisted up again behind the heroes', () => {
  const road = MISSIONS.find((one) => one.theme === 'neakPean');
  const pools = road.zones.findIndex((zone) => zone.exit?.liftsOff);
  const { exit } = road.zones[pools];
  const looks = Array.from({ length: 8 }, (_, i) => ({
    at: i / 8,
    picture: { ready: true, image: { width: 80, height: 100, look: i } },
  }));
  const carrier = { top: 90, flickers: true, frames: looks };

  function cradleDrawn(stage, tickCount = 0) {
    const pictures = [];
    const context = { drawImage: ({ look }, x, y) => pictures.push({ look, x, y }) };

    const game = { terrain: road.terrain, tickCount, stage, missionIndex: road.index };
    const cameraX = exit.x + (stage.zoneIndex > pools ? exit.shift : 0) - 100;
    const backdrop = { rides: { npHoist: { carrier } } };
    drawExits(createPainter(context), { game, mission: road, backdrop, cameraX });

    return pictures;
  }

  it('burns in its first looks while it waits and in its last ones where it landed', () => {
    const ticks = [0, 7, 14, 21];
    const waiting = ticks.map((tick) => cradleDrawn({ zoneIndex: pools, exit: null }, tick)[0]);
    const landed = ticks.map((tick) => cradleDrawn({ zoneIndex: pools + 1 }, tick)[0]);

    expect(waiting.map(({ look }) => look)).toEqual([0, 1, 2, 3]);
    expect(landed.map(({ look }) => look)).toEqual([4, 5, 6, 7]);
  });

  it('rises from where it stood and is drawn no more once it is out of the picture', () => {
    const [standing] = cradleDrawn({ zoneIndex: pools + 1 });
    const [rising] = cradleDrawn({ zoneIndex: pools + 1, liftOff: 80 });

    expect(rising.x).toBe(standing.x);
    expect(rising.y).toBeLessThan(standing.y - 30);
    expect(cradleDrawn({ zoneIndex: pools + 1, liftOff: 240 })).toEqual([]);
    expect(cradleDrawn({ zoneIndex: pools + 2 })).toEqual([]);
  });
});
