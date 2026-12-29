import { describe, expect, it } from 'vitest';
import { tintEases } from '../../../../../src/render/scene/clear-water/tint-ease.js';

const river = { zone: 1, from: 0, to: 400, level: 196, look: 'bridge' };
const pond = { zone: 2, from: 400, to: 900, level: 196, look: 'shrine', eases: true };

describe("one zone's water going over into the next one's", () => {
  it("lays the first one's colour on over the second, thinner step by step", () => {
    const steps = tintEases(pond, [river, pond]);

    expect(steps[0]).toMatchObject({ from: 400, flood: river });
    for (const [i, step] of steps.slice(1).entries()) {
      expect(step.from).toBe(steps[i].to);
      expect(step.alpha).toBeLessThan(steps[i].alpha);
    }

    expect(steps[0].alpha).toBeLessThan(1);
    expect(steps.at(-1).alpha).toBeGreaterThan(0);
  });

  it('leaves alone a water that does not ask for it', () => {
    expect(tintEases({ ...pond, eases: undefined }, [river])).toEqual([]);
  });

  it('leaves alone waters on two levels, which run down to each other', () => {
    expect(tintEases(pond, [{ ...river, level: 180 }])).toEqual([]);
  });

  it('has nothing to go over from where no water lies before it', () => {
    expect(tintEases(pond)).toEqual([]);
  });
});
