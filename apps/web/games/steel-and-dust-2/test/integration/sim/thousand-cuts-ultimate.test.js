import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { ULTIMATES } from '../../../src/data/ultimates/index.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';
import { raiders, startUltimate, watchUltimate } from '../../support/ult-field.js';

const originalRandom = Math.random;

const runTo = (game, time) => {
  while (game.player.stateTime < time) {
    runTicks(game, 1);
  }
};

describe("the Angkor Warrior's Thousand Cuts", () => {
  beforeEach(() => {
    Math.random = seededRandom(23);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('cuts through every raider, leaving cuts and copies of himself, then every cut lands at once', () => {
    const game = startUltimate('angkor');
    const standing = game.player.y;
    const cuts = new Set();
    const copies = new Set();
    let hpBeforeRelease = null;
    const seen = watchUltimate(game, (current, watched) => {
      for (const summon of current.summons) {
        if (summon.kind === 'hangingCut') {
          cuts.add(summon);
        }

        if (summon.kind === 'lightCopy') {
          copies.add(summon);
        }
      }

      if (current.player.stateTime === ULTIMATES.angkor.releaseAt - 1 && !hpBeforeRelease) {
        hpBeforeRelease = raiders(current).map((raider) => raider.hp);
      }

      watched.cutsHanging = Math.max(
        watched.cutsHanging ?? 0,
        current.summons.filter((summon) => summon.kind === 'hangingCut').length,
      );
    });
    expect(seen.kinds).toEqual(new Set(['hangingCut', 'lightCopy', 'burst']));
    const { passes, cut, sever, burst, leapHeight } = ULTIMATES.angkor;
    // a cut hangs on a raider for every pass, all of them at once before they land
    expect(cuts.size).toBe(passes.length);
    expect(seen.cutsHanging).toBe(passes.length);
    expect(new Set([...cuts].map((hanging) => hanging.target))).toEqual(new Set(raiders(game)));
    // a copy of him is left where he stopped after every pass but the last, facing both ways
    expect(copies.size).toBe(passes.length - 1);
    expect(new Set([...copies].map((copy) => copy.direction))).toEqual(new Set([1, -1]));
    raiders(game).forEach((raider, i) => {
      const made = [...cuts].filter((hanging) => hanging.target === raider).length;
      expect(raider.maxHp - hpBeforeRelease[i]).toBe(cut.damage * made);
      expect(raider.maxHp - raider.hp).toBeGreaterThanOrEqual(
        (cut.damage + sever.damage) * made + burst.damage,
      );
    });
    expect(seen.lowest).toBeCloseTo(standing - leapHeight, 0);
    expect(game.summons.filter((summon) => summon.kind !== 'burst')).toEqual([]);
    expect(game.player).toMatchObject({ state: 'idle', invincible: 40, y: standing, cuts: null });
  });

  it('the cuts land together, one great slash across the field, and every copy swings', () => {
    const game = startUltimate('angkor');
    const { releaseAt } = ULTIMATES.angkor;
    runTo(game, releaseAt);
    const severed = game.summons.filter((summon) => summon.kind === 'hangingCut');
    expect(severed.length).toBeGreaterThan(0);
    expect(severed.every((hanging) => hanging.severedAt !== null)).toBe(true);
    expect(game.summons.filter((summon) => summon.sprite === 'sever')).toHaveLength(severed.length);
    const copies = game.summons.filter((summon) => summon.kind === 'lightCopy');
    expect(copies.every((copy) => copy.swungAt !== null)).toBe(true);
    const [slash] = game.effects.filter((effect) => effect.kind === 'screenCut');
    // across the middle of the field (the camera may have eased on a pixel since)
    expect(Math.abs(slash.x - (game.camera.x + VIEW_WIDTH / 2))).toBeLessThan(4);
    expect(game.slashBandTime).toBe(0);
  });

  it('turns through the air among them, his blade cutting on every turn', () => {
    const game = startUltimate('angkor');
    const { leapAt, landAt, leapHeight, turn } = ULTIMATES.angkor;
    const standing = game.player.y;
    runTo(game, leapAt);
    const before = raiders(game).reduce((sum, { hp }) => sum + hp, 0);
    let highest = standing;
    while (game.player.stateTime < landAt - 1) {
      runTicks(game, 1);
      highest = Math.min(highest, game.player.y);
    }

    const dealt = before - raiders(game).reduce((sum, { hp }) => sum + hp, 0);
    expect(highest).toBeCloseTo(standing - leapHeight, 0);
    expect(dealt).toBeGreaterThanOrEqual(turn.damage * 3);
  });

  it('springs light out of the road both ways, past both edges of the screen', () => {
    const game = startUltimate('angkor');
    const beams = new Set();
    watchUltimate(game, ({ summons }) => {
      summons.filter(({ sprite }) => sprite === 'angkorBeam').forEach((beam) => beams.add(beam));
    });
    const xs = [...beams].map(({ x }) => x);
    expect(beams.size).toBe(ULTIMATES.angkor.lightSprings * 2);
    expect(Math.min(...xs)).toBeLessThan(game.camera.x);
    expect(Math.max(...xs)).toBeGreaterThan(game.camera.x + VIEW_WIDTH);
  });

  it('the light strikes each raider once and throws it away from him', () => {
    const game = startUltimate('angkor');
    const { landAt, burst } = ULTIMATES.angkor;
    runTo(game, landAt - 1);
    const before = new Map(raiders(game).map((raider) => [raider, raider.hp]));
    const thrown = new Set();
    watchUltimate(game, ({ player }) => {
      for (const [raider, hp] of before) {
        if (raider.hp < hp && !thrown.has(raider)) {
          expect(Math.sign(raider.vx)).toBe(Math.sign(raider.x - player.x));
          thrown.add(raider);
        }
      }
    });
    expect(thrown.size).toBe(before.size);
    raiders(game).forEach((raider) => expect(before.get(raider) - raider.hp).toBe(burst.damage));
  });
});
