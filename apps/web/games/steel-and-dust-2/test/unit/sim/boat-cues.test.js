import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { callOut, stepsGone, tread } from '../../../src/sim/hazards/boat-cues.js';
import { sail } from '../../../src/sim/hazards/boat-motion.js';

const { gait } = BOAT_KINDS.elephant;
const CYCLE = gait.frames * gait.stride;

function scene(over = {}) {
  const sounds = [];
  const boat = { kind: 'elephant', x: 200, y: 112, width: 104, mooring: 900, ...over };
  const game = {
    tickCount: 0,
    player: { x: 180 },
    fighters: [],
    particles: [],
    summons: [],
    camera: { x: 0 },
    io: { sfx: (key) => sounds.push(key) },
  };

  return { game, boat, sounds };
}

function call({ game, boat }, ticks) {
  for (let i = 0; i < ticks; i++) {
    game.tickCount++;
    callOut(game, boat);
  }
}

describe('what a boat calls', () => {
  it('rings now and then while a hero is near and it waits, and is silent for one far off', () => {
    const near = scene();
    call(near, 320);
    expect(near.sounds).toEqual(['bell', 'bell', 'bell']);

    const far = scene();
    far.game.player.x = -400;
    call(far, 320);
    expect(far.sounds).toEqual([]);
  });

  it('calls once as it leaves and once as it lands, its trunk going up', () => {
    const ride = scene({ sailing: true });
    call(ride, 50);
    expect([ride.sounds, ride.boat.calledAt]).toEqual([['trumpet'], 1]);

    ride.boat.x = 900;
    call(ride, 50);
    expect([ride.sounds, ride.boat.calledAt]).toEqual([['trumpet', 'trumpet'], 51]);
  });

  it('rings a ferry on its way, but for as long as it is hushed', () => {
    const ferry = scene({
      kind: 'ropeRaft',
      width: 96,
      sailing: true,
      hush: { from: 120, to: 260 },
    });
    const heardAt = [];
    ferry.game.io.sfx = (key) => heardAt.push([key, ferry.game.tickCount]);
    call(ferry, 450);

    expect(heardAt).toEqual([
      ['bell', 1],
      ['bell', 260],
      ['bell', 410],
    ]);
  });

  it('drinks and blows once in its pool, with no trumpet', () => {
    const ride = scene({ sailing: true, wallow: { from: 220, to: 400, speed: 0.4 } });
    call(ride, 60);

    expect(ride.sounds).toEqual(['trumpet', 'splash']);
    expect(ride.boat.sprays).toBe(true);
  });

  it('says nothing for a boat without a voice', () => {
    const ride = scene({ kind: 'ferry' });
    call(ride, 200);
    expect(ride.sounds).toEqual([]);
  });
});

describe('the footfalls of a beast', () => {
  function walk(ride, way) {
    for (let gone = 0; gone < way; gone += 0.5) {
      sail(ride.game, ride.boat, 0.5);
      tread(ride.game, ride.boat);
    }
  }

  it('come by the way gone, each foot once a stride, only the fore feet heard', () => {
    const ride = scene();
    walk(ride, CYCLE);
    const heard = gait.falls.filter(([, , loud]) => loud).length;

    expect(ride.sounds).toEqual(Array(heard).fill('land'));
    expect(ride.game.summons.map(({ sprite }) => sprite)).toEqual(gait.falls.map(() => gait.puff));
    expect(ride.game.summons.every(({ y }) => y === 112 + gait.feet)).toBe(true);
  });

  it('are still while it stands, however long', () => {
    const ride = scene();
    for (let i = 0; i < 300; i++) {
      tread(ride.game, ride.boat);
    }

    expect(ride.game.summons).toEqual([]);
  });

  it('leaves the dust of a cart behind its wheel, and none where it rolls through the pool', () => {
    const wallow = { from: 270, to: 900, speed: 0.4 };
    const { trails, stride } = BOAT_KINDS.oxCart.gait;
    const raised = (x) => {
      const ride = scene({ kind: 'oxCart', mooring: undefined, target: { wallow }, x });
      walk(ride, trails.every * stride * 4);

      return ride.game.summons.filter(({ sprite }) => sprite === trails.sprite);
    };

    expect(raised(100)).toHaveLength(trails.at.length * 4);
    expect(raised(400)).toEqual([]);
  });

  it('come out even over its whole way: it stands still on the step it set out from', () => {
    for (const mooring of [900, 1456, 1461]) {
      const { boat } = scene({ mooring });
      const start = stepsGone(boat, gait);
      const ways = [1, 20, 21].map((frames) => gait.stride * frames);
      const frames = ways.map((way) => stepsGone({ ...boat, x: boat.x + way, way }, gait) - start);
      const landed = stepsGone({ ...boat, x: mooring, way: mooring - boat.x }, gait);

      expect((landed - start) % gait.frames).toBe(0);
      expect(landed).toBeGreaterThan(start);
      frames.forEach((count, i) => {
        expect(Math.abs(count - [1, 20, 21][i])).toBeLessThanOrEqual(1);
      });
    }
  });

  it('splash foot by foot at the edge of the pool, a cart beside him in it too', () => {
    const wallow = { from: 270, to: 900, speed: 0.4 };
    const kinds = (ride) => {
      walk(ride, CYCLE);

      return new Set([...ride.game.particles, ...ride.game.summons].map(({ kind }) => kind));
    };

    expect(kinds(scene({ wallow }))).toEqual(new Set(['spark', 'burst']));
    const beside = { kind: 'oxCart', mooring: undefined, target: { wallow } };
    expect(kinds(scene({ ...beside, x: 300 }))).toEqual(new Set(['spark']));
    expect(kinds(scene({ ...beside, x: 100 }))).toEqual(new Set(['burst']));
  });

  it('throw up water in its pool, not dust', () => {
    const ride = scene({ wallow: { from: 0, to: 900, speed: 0.4 } });
    walk(ride, CYCLE);

    expect(new Set(ride.game.particles.map(({ kind }) => kind))).toEqual(new Set(['spark']));
    expect(ride.game.summons).toEqual([]);
  });
});
