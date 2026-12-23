import { afterEach, describe, expect, it } from 'vitest';
import { AP_SWOOP } from '../../../src/data/ap.js';
import { marksOf, pathY, swoopPath } from '../../../src/sim/bosses/ap-path.js';
import { COURT, apCourt } from '../../support/ap-court.js';

const ROAD = 184;
const HIGH = ROAD - 82;

let leave = () => {};
afterEach(() => leave());

// her way from `from` through a hero at `to`, both from the court's left wall
function wayOf({ from, to, up = 0, court = COURT }) {
  const setting = apCourt({ at: to, court });
  ({ leave } = setting);
  const { game, left } = setting;
  game.player.y -= up;

  const boss = { x: left + from, y: HIGH, facing: Math.sign(to - from), scale: 1.5, def: {} };
  Object.assign(boss, { side: 'enemy', def: { boss: true, halfWidth: 16 } });
  const path = swoopPath(game, boss, game.player);
  const heightAt = (x) => ROAD - pathY(game, path, left + x);

  return { game, left, path, heightAt };
}

const bare = { ...COURT, fences: [] };

describe('the way of a swoop', () => {
  it('goes down at once, level at head height through the hero, then up and out', () => {
    const { heightAt } = wayOf({ from: 340, to: 180, court: bare });

    expect(heightAt(340)).toBe(ROAD - HIGH);
    for (const x of [290, 240, 180, 155]) {
      expect(heightAt(x), `at ${x}`).toBeCloseTo(AP_SWOOP.over, 5);
    }

    expect(heightAt(102)).toBeCloseTo(ROAD - HIGH, 5);
  });

  it('skims over the lintel a hero stands under, clear of them', () => {
    const { heightAt } = wayOf({ from: 200, to: 320, court: bare });

    expect(heightAt(320)).toBeGreaterThanOrEqual(48 + 20);
    expect(heightAt(244)).toBeCloseTo(AP_SWOOP.over, 5);
  });

  it('is level with a hero up on a ledge, over one who drops off it', () => {
    const { heightAt } = wayOf({ from: 200, to: 320, up: 48, court: bare });

    expect(heightAt(320)).toBeCloseTo(48 + AP_SWOOP.over, 5);
  });

  it('ends on the first thicket between them, and on none that lies well behind the hero', () => {
    const caught = wayOf({ from: 340, to: 110 });
    expect(caught.path.caughtBy.x - caught.left).toBe(240);

    expect(wayOf({ from: 340, to: 330 - 60 }).path.caughtBy?.x - caught.left).toBe(240);
    leave();
    expect(wayOf({ from: 230, to: 200 }).path.caughtBy).toBeNull();
  });

  it('finds the thicket even from right beside it', () => {
    expect(wayOf({ from: 256, to: 190 }).path.caughtBy).not.toBeNull();
  });

  it('is marked from under her to where she climbs, or to the thorns', () => {
    const open = wayOf({ from: 340, to: 180, court: bare });
    const marks = marksOf(open.game, open.path).map(({ x }) => x - open.left);
    expect(marks[0]).toBe(330);
    expect(marks.at(-1)).toBeLessThan(180);
    leave();

    const thorny = wayOf({ from: 340, to: 180 });
    expect(marksOf(thorny.game, thorny.path).at(-1).x - thorny.left).toBeGreaterThanOrEqual(240);
  });
});
