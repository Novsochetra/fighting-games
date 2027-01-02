import { describe, expect, it } from 'vitest';
import { FLOOD, HARPOON_AT, PRESSURE } from '../../../src/data/enemies/pressure-king-beats.js';
import { ledgesOf } from '../../../src/sim/bosses/pressure-king/place.js';
import {
  HARPOON_RULE,
  harpoonBox,
  harpoonRow,
} from '../../../src/sim/hazards/pressure-king-harpoon.js';
import { chargeOf, depthOf, isLive } from '../../../src/sim/hazards/pressure-king-flood.js';
import { isBlowing, jointShare } from '../../../src/sim/hazards/pressure-king-steam.js';

const FLOOR = 176;
const TALL = 32;
const JUMP = 53;

function harpoonAt(far, direction = 1) {
  const from = { x: 100, y: FLOOR - 70 };
  const shot = { from, row: FLOOR - HARPOON_AT.low, far, direction, sticksAt: null };

  return { ...shot, x: from.x + direction * far, y: harpoonRow(shot, far) };
}

describe('the harpoon', () => {
  it('goes over the head of one who stands at its muzzle, and strikes only as low as it is', () => {
    for (let far = 0; far < 160; far += 8) {
      const shot = harpoonAt(far);
      const { x, y, width, height } = harpoonBox(shot);
      if (HARPOON_RULE.armed(shot)) {
        expect(x).toBeGreaterThanOrEqual(shot.from.x + 40);
        expect(y + height).toBeGreaterThan(FLOOR - TALL);
        expect(width).toBeGreaterThan(0);
      }
    }
  });

  it('is low enough to jump once it flies level, to either side', () => {
    for (const direction of [-1, 1]) {
      const shot = harpoonAt(200, direction);
      expect(shot.y).toBe(FLOOR - HARPOON_AT.low);
      const { x, y, width } = harpoonBox(shot);
      expect(FLOOR - y).toBeLessThan(JUMP - 20);
      expect(direction > 0 ? x + width : x).toBe(shot.x);
    }
  });

  it('hurts nobody as it is pulled in', () => {
    expect(HARPOON_RULE.armed({ ...harpoonAt(200), sticksAt: 30 })).toBe(false);
  });
});

describe('a joint in the floor', () => {
  it('blows when its sign is full, for as long as told and no longer', () => {
    const joint = (time) => ({ time, blowsIn: PRESSURE.first });
    expect(jointShare(joint(PRESSURE.first))).toBe(1);
    expect(isBlowing(joint(PRESSURE.first - 1))).toBe(false);
    expect(isBlowing(joint(PRESSURE.first))).toBe(true);
    expect(isBlowing(joint(PRESSURE.first + PRESSURE.blows))).toBe(false);
  });
});

describe('the flood', () => {
  const flood = (time, drainsAt = FLOOD.drains) => ({ time, drainsAt });

  it('is only water but for three short strikes, each told a second ahead', () => {
    let live = 0;
    for (let time = 0; time < FLOOD.over; time++) {
      live += isLive(flood(time)) ? 1 : 0;
    }

    expect(live).toBe(FLOOD.strikes.length * FLOOD.shocks);
    for (const beat of FLOOD.strikes) {
      expect(chargeOf(flood(beat - FLOOD.warn))).toBe(0);
      expect(chargeOf(flood(beat - 1))).toBeGreaterThan(0.9);
      expect(chargeOf(flood(beat + FLOOD.shocks))).toBeNull();
    }
  });

  it('stands before the first of them, and is gone by the end', () => {
    expect(depthOf(flood(FLOOD.stands))).toBe(depthOf(flood(FLOOD.strikes[0])));
    expect(depthOf(flood(FLOOD.over))).toBe(0);
  });

  it('strikes no more once he has let go of it', () => {
    const [, second] = FLOOD.strikes;
    expect(isLive(flood(second, second - 20))).toBe(false);
    expect(chargeOf(flood(second - 4, second - 20))).toBeNull();
  });
});

describe('the ledges over the dock', () => {
  const ledgesWith = (...platforms) =>
    ledgesOf(
      { terrain: { heights: new Int16Array(600).fill(FLOOR), platforms } },
      { left: 100, right: 484 },
    );

  it('are those a hero can jump onto and that lie on the screen', () => {
    const ledge = { x: 106, y: FLOOR - 50, width: 70 };
    expect(ledgesWith(ledge)).toEqual([ledge]);
    expect(ledgesWith({ ...ledge, y: FLOOR - 70 })).toEqual([]);
    expect(ledgesWith({ ...ledge, y: FLOOR - 12 })).toEqual([]);
    expect(ledgesWith({ ...ledge, x: 20 })).toEqual([]);
  });
});
