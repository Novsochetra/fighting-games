import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../../src/data/boats.js';
import { pictureFrame, wayFled } from '../../../../src/render/scene/boat-frames.js';

const { gait, under, ...deck } = BOAT_KINDS.elephant;
const [body, head, spray] = under;
const frame = (picture, boat, tick = 0) => pictureFrame(picture, { boat, gait, tick });

describe("the frames of a beast's strips", () => {
  it('walk by the way gone, whatever the clock says', () => {
    const at = (way) => frame(body, { moving: true, way }, way * 31);

    expect(at(0)).toBe(gait.starts);
    expect(at(gait.stride * 3)).toBe(gait.starts + 3);
    expect(at(gait.stride * gait.frames)).toBe(gait.starts);
    expect(frame(body, { moving: true, way: 6 }, 5)).toBe(
      frame(body, { moving: true, way: 6 }, 900),
    );
  });

  it('stand in a loop of their own by the clock', () => {
    const { from, frames, period } = body.stands;

    expect(frame(body, { way: 77 }, 0)).toBe(from);
    expect(frame(body, { way: 77 }, period * (frames + 1))).toBe(from + 1);
  });

  it('raise the trunk as it calls, hold it and lower it the same way, walking or not', () => {
    const { from, frames, period, hold } = head.raises;
    const up = frames * period;
    const at = (age) => frame(head, { moving: true, way: 0, calledAt: 100 }, 100 + age);

    expect([at(0), at(up), at(up + hold), at(2 * up + hold - 1)]).toEqual([
      from,
      from + frames - 1,
      from + frames - 1,
      from,
    ]);
    expect(at(2 * up + hold)).toBe(gait.starts);
  });

  it('bring a hushed bell to where it hangs straight, and set it off again from there', () => {
    const { loops } = BOAT_KINDS.ropeRaft;
    const half = (loops.frames / 2) * loops.period;
    const boat = { hush: { from: half + 5, to: half * 6 + 1 } };
    const at = (tick) => frame(BOAT_KINDS.ropeRaft, boat, tick);

    expect(at(half + 7)).toBe(loops.frames / 2 + 1);
    const still = [2, 3, 4, 5, 6].map((halves) => at(half * halves + 3));
    expect(new Set(still)).toEqual(new Set([0]));
    expect(at(half * 7)).toBe(loops.frames / 2);
    expect(at(half * 7 + loops.period)).toBe(loops.frames / 2 + 1);
  });

  it('drink where they land in water, once they have called: down, then to the mouth and back', () => {
    const { from, frames, lowers, period, dips, swallows, after } = head.drinks;
    const { raises } = head;
    const starts = 100 + 2 * raises.frames * raises.period + raises.hold + after;
    const landed = { way: 0, calledAt: 100, hasLanded: true, drinks: true };
    const seen = Array.from({ length: 600 }, (_, age) => frame(head, landed, starts + age));
    const steps = seen.filter((one, i) => one !== seen[i - 1]);
    const dip = from + lowers - 1;
    const mouth = from + frames - 1;
    const curls = Array.from({ length: frames - lowers + 1 }, (_, i) => dip + i);

    expect(frame(head, landed, starts - 1)).toBeLessThan(from);
    expect(steps.slice(0, lowers)).toEqual([from, from + 1, from + 2, dip]);
    expect(steps.slice(lowers - 1, lowers - 1 + 2 * curls.length)).toEqual([
      ...curls,
      ...curls.toReversed().slice(1),
      dip + 1,
    ]);
    const round = dips + swallows + 2 * (frames - lowers - 1) * period;
    const one = seen.slice((lowers - 1) * period, (lowers - 1) * period + round);
    expect(one.filter((shown) => shown === dip)).toHaveLength(dips);
    expect(one.filter((shown) => shown === mouth)).toHaveLength(swallows);

    expect(frame(head, { ...landed, drinks: undefined }, starts + 40)).toBeLessThan(from);
    expect(frame(head, { ...landed, hasLanded: false }, starts + 40)).toBeLessThan(from);
  });

  it('blow only from a trunk held up in the pool, and once', () => {
    const { frames, period } = head.raises;
    const held = 100 + frames * period + 2;
    const { sprays } = spray;
    const last = held + sprays.frames * sprays.period;

    expect(frame(spray, { calledAt: 100, sprays: true }, held)).toBe(0);
    expect(frame(spray, { calledAt: 100, sprays: true }, 101)).toBeNull();
    expect(frame(spray, { calledAt: 100, sprays: false }, held)).toBeNull();
    expect(frame(spray, {}, held)).toBeNull();
    expect(frame(spray, { calledAt: 100, sprays: true }, last - 3)).toBe(sprays.frames - 1);
    expect(frame(spray, { calledAt: 100, sprays: true }, last)).toBeNull();
  });

  it('swing the bell always', () => {
    expect(frame(deck, { moving: true, way: 0 }, deck.loops.period)).toBe(1);
  });
});

describe('the frames of a cart that goes over', () => {
  const { under: loose, ...wreck } = BOAT_KINDS.oxCartWreck;
  const [ox] = loose;

  it('play once from the tick it tips, and lie there after', () => {
    const { frames, period } = wreck.topples;
    const at = (age) => frame(wreck, { tippedAt: 40 }, 40 + age);

    expect([at(0), at(period), at(frames * period), at(9000)]).toEqual([
      0,
      1,
      frames - 1,
      frames - 1,
    ]);
    expect(frame(wreck, {}, 7)).toBe(frames - 1);
  });

  it('let its ox off from the step it stood in, faster and faster, its feet by its own way', () => {
    const cart = { tippedAt: 40, way: 30, moving: true };
    const fled = (age) => wayFled(ox.flees, { boat: cart, tick: 40 + age });

    const { gait: trot } = BOAT_KINDS.oxCart;
    const inHarness = pictureFrame(BOAT_KINDS.oxCart, { boat: cart, gait: trot, tick: 40 });

    expect(frame(ox, cart, 40)).toBe(inHarness);
    expect(fled(0)).toBe(0);
    expect(fled(20) - fled(10)).toBeGreaterThan(fled(10));
    expect(fled(80) - fled(79)).toBeCloseTo(ox.flees.speed);
    expect(frame(ox, { way: 30 }, 40)).toBeNull();
  });
});
