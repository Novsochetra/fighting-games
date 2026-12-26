import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { ULTIMATES } from '../../../src/data/ultimates/index.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';
import { raiders, startUltimate, watchUltimate } from '../../support/ult-field.js';

const originalRandom = Math.random;

describe("the Angkor Warrior's Thousand Cuts", () => {
  beforeEach(() => {
    Math.random = seededRandom(23);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('cuts through every raider, leaving cuts and carvings, then every cut lands at once', () => {
    const game = startUltimate('angkor');
    const standing = game.player.y;
    const cuts = new Set();
    const carvings = new Set();
    let hpBeforeRelease = null;
    const seen = watchUltimate(game, (current, watched) => {
      for (const summon of current.summons) {
        if (summon.kind === 'hangingCut') {
          cuts.add(summon);
        }

        if (summon.kind === 'carving') {
          carvings.add(summon);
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
    expect(seen.kinds).toEqual(new Set(['hangingCut', 'carving', 'burst']));
    const { passes, cut, sever, split, leapHeight } = ULTIMATES.angkor;
    // a cut hangs on a raider for every pass, all of them at once before they land
    expect(cuts.size).toBe(passes.length);
    expect(seen.cutsHanging).toBe(passes.length);
    expect(new Set([...cuts].map((hanging) => hanging.target))).toEqual(new Set(raiders(game)));
    // his shape is left carved where he stopped after every pass but the last, facing both ways
    expect(carvings.size).toBe(passes.length - 1);
    expect(new Set([...carvings].map((carving) => carving.direction))).toEqual(new Set([1, -1]));
    raiders(game).forEach((raider, i) => {
      const made = [...cuts].filter((hanging) => hanging.target === raider).length;
      expect(raider.maxHp - hpBeforeRelease[i]).toBe(cut.damage * made);
      expect(raider.maxHp - raider.hp).toBeGreaterThanOrEqual(
        (cut.damage + sever.damage) * made + split.damage,
      );
    });
    expect(seen.lowest).toBe(standing - leapHeight);
    expect(game.summons.filter((summon) => summon.kind !== 'burst')).toEqual([]);
    expect(game.player).toMatchObject({ state: 'idle', invincible: 40, y: standing, cuts: null });
  });

  it('the cuts land together, one great slash across the field, and every carving swings', () => {
    const game = startUltimate('angkor');
    const { releaseAt } = ULTIMATES.angkor;
    while (game.player.stateTime < releaseAt) {
      runTicks(game, 1);
    }

    const severed = game.summons.filter((summon) => summon.kind === 'hangingCut');
    expect(severed.length).toBeGreaterThan(0);
    expect(severed.every((hanging) => hanging.severedAt !== null)).toBe(true);
    expect(game.summons.filter((summon) => summon.sprite === 'sever')).toHaveLength(severed.length);
    const carvings = game.summons.filter((summon) => summon.kind === 'carving');
    expect(carvings.every((carving) => carving.swungAt !== null)).toBe(true);
    const [slash] = game.effects.filter((effect) => effect.kind === 'screenCut');
    // across the middle of the field (the camera may have eased on a pixel since)
    expect(Math.abs(slash.x - (game.camera.x + VIEW_WIDTH / 2))).toBeLessThan(4);
    expect(game.slashBandTime).toBe(0);
  });

  it('the last chop sends his sweep both ways, past both edges of the screen', () => {
    const game = startUltimate('angkor');
    const { chopAt } = ULTIMATES.angkor;
    while (game.player.stateTime < chopAt) {
      runTicks(game, 1);
    }

    const flying = game.summons.filter((summon) => summon.flight);
    const ways = flying.map(({ sprite, direction }) => [sprite, direction * game.player.facing]);
    expect(ways).toEqual([
      ['angkorSweep', 1],
      ['angkorSweepSmall', -1],
    ]);
    watchUltimate(game);
    const xs = flying.map((sweep) => sweep.x);
    expect(Math.min(...xs)).toBeLessThan(game.camera.x);
    expect(Math.max(...xs)).toBeGreaterThan(game.camera.x + VIEW_WIDTH);
  });

  it('the sweep throws each raider once, the nearer first, away from where he chopped', () => {
    const game = startUltimate('angkor');
    const { chopAt, split } = ULTIMATES.angkor;
    while (game.player.stateTime < chopAt - 1) {
      runTicks(game, 1);
    }

    const before = new Map(raiders(game).map((raider) => [raider, raider.hp]));
    const thrown = [];
    watchUltimate(game, ({ player }) => {
      for (const [raider, hp] of before) {
        if (raider.hp < hp && !thrown.includes(raider)) {
          expect(hp - raider.hp).toBe(split.damage);
          expect(Math.sign(raider.vx)).toBe(Math.sign(raider.x - player.x));
          thrown.push(raider);
        }
      }
    });
    expect(thrown).toHaveLength(before.size);
    raiders(game).forEach((raider) => expect(before.get(raider) - raider.hp).toBe(split.damage));
  });
});
