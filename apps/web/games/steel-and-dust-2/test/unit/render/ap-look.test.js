import { describe, expect, it } from 'vitest';
import { AP_ARRIVAL, AP_END } from '../../../src/data/ap.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { isGone } from '../../../src/render/fighters/ap-light.js';
import { firefliesOverCrown, firefliesRound } from '../../../src/render/fighters/ap-fireflies.js';
import { bodyShare, lookOf } from '../../../src/render/fighters/ap-look.js';
import { chinOf } from '../../../src/sim/bosses/ap-chin.js';
import { isOverFace, woundRound } from '../../../src/render/fighters/ap-ribbon-light.js';

const ap = (own = {}) => ({
  ...{ def: ENEMY_TYPES.ap, x: 200, y: 110, scale: 1.5, animTime: 0 },
  ...{ state: 'idle', move: null, moveTime: 0, ai: { greeted: true } },
  ...own,
});

const inMove = (id, moveTime) => ap({ state: 'attack', move: ENEMY_MOVES[id], moveTime });

describe("the Ap's light", () => {
  it('is out before she has come and while she has put it out, and she with it', () => {
    for (const dark of [ap({ ai: {} }), inMove('apArrives', 100), inMove('lightsOut', 40)]) {
      expect(lookOf(dark)).toBeNull();
      expect(isGone(dark)).toBe(true);
    }

    expect(isGone(ap())).toBe(false);
    expect(bodyShare(ap())).toBe(1);
  });

  it('narrows to a streak before a swoop and shrinks before it goes out', () => {
    const calm = lookOf(ap());
    expect(lookOf(inMove('apSwoop', 40)).tall).toBeLessThan(calm.tall / 2);
    expect(lookOf(inMove('apSwoop', 40)).wide).toBeGreaterThan(calm.wide);
    expect(lookOf(inMove('lightsOut', 22)).wide).toBeLessThan(calm.wide / 4);
  });

  it('keeps only a stub of its ribbon on the thorns', () => {
    expect(lookOf(ap()).links).toBe(12);
    expect(lookOf(inMove('apCaught', 60)).links).toBe(3);
  });

  it('turns to gold as she yields, its ribbon first, and leaves her strip to draw her in', () => {
    const yielding = (phase, time) => ap({ state: 'ko', yielding: { phase, time } });
    expect(lookOf(yielding('bow', 10))).toMatchObject({ warm: 0, links: 12, casts: 1 });
    expect(lookOf(yielding('bow', 50))).toMatchObject({ warm: 0.75, links: 0 });
    expect(lookOf(yielding('shrink', 4)).warm).toBe(1);
    expect(lookOf(yielding('shrink', AP_END.shrink))).toMatchObject({ wide: 15, casts: 0 });
    expect(lookOf(yielding('drift', 5))).toBeNull();

    for (const [phase, time] of [
      ['bow', 10],
      ['shrink', 60],
      ['drift', 5],
    ]) {
      expect(bodyShare(yielding(phase, time)), phase).toBe(1);
    }

    expect(bodyShare(yielding('rest', 5))).toBe(0);
  });
});

describe('the Ap as she goes and comes', () => {
  const shares = (id, from, to) =>
    Array.from({ length: to - from }, (_, i) => bodyShare(inMove(id, from + i + 1)));

  it('fades a quarter at a time, and is out of sight before her light goes', () => {
    for (const [id, from] of [
      ['lightsOut', 0],
      ['falseLights', 20],
    ]) {
      const going = shares(id, from, ENEMY_MOVES[id].startup);
      expect([...new Set(going)], id).toEqual([1, 0.75, 0.5, 0.25, 0]);
    }
  });

  // four big steps, and dark in the middle of them, she went dull halfway down
  it('gathers out of her light in eight small steps as she arrives, her ribbon after that', () => {
    const { hidden, solid } = AP_ARRIVAL;
    const coming = [...new Set(shares('apArrives', hidden, solid + 1))];
    expect(coming).toEqual(Array.from({ length: 9 }, (_, i) => i / 8));

    const linksAt = (time) => lookOf(inMove('apArrives', time + 1)).links;
    expect(linksAt(solid)).toBe(0);
    expect(linksAt(solid + 12)).toBe(6);
    expect(linksAt(solid + 24)).toBe(12);
  });

  it('is dark with her ribbon out before she fades, in the last few ticks', () => {
    for (const id of ['lightsOut', 'falseLights']) {
      const { startup } = ENEMY_MOVES[id];
      const whole = shares(id, 0, startup).filter((share) => share === 1).length;
      expect(whole, id).toBeGreaterThan(startup * 0.6);
      expect(lookOf(inMove(id, whole + 2)).links, id).toBeLessThan(1);
    }
  });

  it('comes back from among the false lights a quarter at a time, her light with her', () => {
    const { startup, active } = ENEMY_MOVES.falseLights;
    const from = startup + active;
    expect([...new Set(shares('falseLights', from, from + 24))]).toEqual([0.25, 0.5, 0.75, 1]);

    const wide = (time) => lookOf(inMove('falseLights', from + time)).wide;
    expect(wide(2)).toBeLessThan(wide(5));
    expect(wide(5)).toBeLessThan(wide(14));
  });
});

describe('her light out of a swoop', () => {
  const { startup, active, recovery } = ENEMY_MOVES.apSwoop;
  const out = Array.from({ length: recovery + 3 }, (_, i) =>
    lookOf(inMove('apSwoop', startup + active + i)),
  );

  it('comes round again bit by bit while she climbs, and never jumps', () => {
    out.slice(1).forEach((look, i) => {
      expect(Math.abs(look.tall - out[i].tall), `tick ${i}`).toBeLessThan(3);
      expect(Math.abs(look.back - out[i].back), `tick ${i}`).toBeLessThan(1.5);
    });

    expect(out[0]).toMatchObject({ tall: 16, back: 18, round: 0 });
    expect(out[recovery + 2]).toMatchObject({ wide: 46, tall: 46, back: 0, round: 1 });
  });

  it('has no streaks behind it once the dive is over', () => {
    expect(lookOf(inMove('apSwoop', startup + 5)).streaks).toBe(true);
    expect(out.slice(1).some(({ streaks }) => streaks)).toBe(false);
  });
});

describe('her ribbon while she lashes', () => {
  it('is short till the last blow has fallen, and long again after', () => {
    for (const id of ['hairLash', 'hairLashTwice']) {
      const { lashes } = ENEMY_MOVES[id];
      const last = lashes[lashes.length - 1];
      expect(lookOf(inMove(id, 9)).links, id).toBeGreaterThan(6);
      expect(lookOf(inMove(id, 17)).links, id).toBe(6);
      expect(lookOf(inMove(id, last)).links, id).toBe(6);
      expect(lookOf(inMove(id, last + 40)).links, id).toBe(12);
    }
  });
});

describe('her light half beaten', () => {
  const turned = (own) => ({ ...ap(), ai: { greeted: true, turned: true }, ...own });

  it('has more to it, but only from the moment it flares', () => {
    const turns = (moveTime) => turned({ state: 'attack', move: ENEMY_MOVES.apTurns, moveTime });

    expect(lookOf(ap()).turned).toBe(0);
    expect(lookOf(turned()).turned).toBe(1);
    expect(lookOf(turns(10)).turned).toBe(0);
    expect(lookOf(turns(20)).turned).toBe(1);
    expect(lookOf(turns(20)).wide).toBeGreaterThan(lookOf(turned()).wide + 20);
  });

  // jade over the first gold of her face made it green
  it('goes out of her in the first ticks of her bow', () => {
    const bows = (time) => lookOf(turned({ state: 'ko', yielding: { phase: 'bow', time } })).turned;

    expect(bows(0)).toBe(1);
    expect(bows(5)).toBeCloseTo(0.5);
    for (const time of [10, 15, 24, 31, 37, 44]) {
      expect(bows(time), `bow ${time}`).toBe(0);
    }
  });

  it('winds a second strand round the ribbon, from the same root', () => {
    const ribbon = Array.from({ length: 12 }, (_, i) => ({ x: 200, y: 100 + i * 4 }));
    const wound = woundRound(ribbon, 30);
    expect(wound[0]).toEqual(ribbon[0]);

    const aside = wound.map(({ x }) => x - 200);
    expect(Math.max(...aside)).toBeGreaterThan(2);
    expect(Math.min(...aside)).toBeLessThan(-2);
  });
});

describe('where her ribbon hangs', () => {
  const hanging = (links, own) => ({ ...ap(own), facing: 1, ribbon: links });

  it('is over her hair, but behind her when it lies across her face', () => {
    const look = lookOf(ap());
    const down = Array.from({ length: 12 }, (_, i) => ({ x: 199, y: 126 + i * 4 }));
    const up = Array.from({ length: 12 }, (_, i) => ({ x: 201, y: 120 - i * 4 }));
    const streaming = Array.from({ length: 12 }, (_, i) => ({ x: 192 - i * 6, y: 122 - i * 5 }));

    expect(isOverFace(hanging(down), look)).toBe(false);
    expect(isOverFace(hanging(up), look)).toBe(true);
    expect(isOverFace(hanging(streaming), look)).toBe(false);
    expect(isOverFace(hanging(up), { links: 0 })).toBe(false);
  });

  // it broke in pieces behind her hair as she was thrown back, her chin high and well clear of it
  it('stays over her while her head is thrown back over it', () => {
    const thrown = { state: 'hurt', stateTime: 26 };
    const { x, y } = chinOf({ ...ap(thrown), facing: 1 });
    const under = Array.from({ length: 12 }, (_, i) => ({ x: x - 2, y: y + 2 + i * 4 }));
    expect(y).toBeLessThan(chinOf({ ...ap(), facing: 1 }).y - 2);
    expect(isOverFace(hanging(under, thrown), lookOf(ap()))).toBe(false);
  });

  it('is behind her too when it lies level before her mouth, like a tongue', () => {
    const level = Array.from({ length: 12 }, (_, i) => ({ x: 201 + i * 4, y: 119 }));
    expect(isOverFace(hanging(level), lookOf(ap()))).toBe(true);
  });
});

describe('the two strands of her ribbon', () => {
  const drawn = (moveTime) => lookOf(inMove('apSwoop', moveTime)).drawn;
  const { startup, active } = ENEMY_MOVES.apSwoop;

  it('lie close while she dives, or they would beat about each other in corners', () => {
    expect(drawn(5)).toBe(0);
    expect(drawn(startup + 2)).toBe(1);
    expect(drawn(startup + active - 2)).toBe(1);
    expect(drawn(startup + active + 30)).toBe(0);

    const streams = Array.from({ length: 12 }, (_, i) => ({ x: 200 - i * 8, y: 100 }));
    const aside = woundRound(streams, 30, drawn(startup + 2)).map(({ y }) => Math.abs(y - 100));
    expect(Math.max(...aside)).toBeLessThanOrEqual(1);
  });
});

describe('the fireflies about her crown', () => {
  const dazed = (moveTime) => ({ ...inMove('apFound', moveTime), facing: 1 });

  it('go round it while she is dazed, some of them behind her head', () => {
    const all = [30, 60, 90].flatMap((moveTime) => firefliesOverCrown(dazed(moveTime)));
    expect(all).toHaveLength(12);
    expect(all.some(({ isBefore }) => isBefore)).toBe(true);
    expect(all.some(({ isBefore }) => !isBefore)).toBe(true);
    for (const { y } of all) {
      expect(y).toBeLessThan(110 - 15);
    }
  });

  it('come at no other time', () => {
    expect(firefliesOverCrown(dazed(2))).toEqual([]);
    expect(firefliesOverCrown({ ...inMove('apCaught', 40), facing: 1 })).toEqual([]);
    expect(firefliesOverCrown(ap())).toEqual([]);
  });
});

describe('the fireflies about the false lights', () => {
  it('keep away from the true one', () => {
    const boss = ap({ x: 260, y: 130, ai: { greeted: true, ring: { x: 200, y: 130 } } });
    for (let tick = 0; tick < 600; tick += 20) {
      for (const { x, y } of firefliesRound(boss, tick, 16)) {
        expect(Math.hypot(x - boss.x, y - boss.y)).toBeGreaterThanOrEqual(29.9);
      }
    }
  });
});
