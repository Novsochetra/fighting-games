import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { ULTIMATES } from '../../../src/data/ultimates/index.js';
import { heapAt } from '../../../src/sim/ultimates/lion-pride.js';
import { seededRandom } from '../../support/seeded-random.js';
import { everyRaiderHurt, raiders, startUltimate, watchUltimate } from '../../support/ult-field.js';

const originalRandom = Math.random;

describe("each Shade's ultimate", () => {
  beforeEach(() => {
    Math.random = seededRandom(23);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('Moss: plants the blade and raises brambles that reach every raider, then blooms', () => {
    const game = startUltimate('moss');
    expect(game.ultFreeze).toBe(ULTIMATES.moss.intro);
    const seen = watchUltimate(game);
    expect(seen.kinds).toEqual(new Set(['thorn']));
    expect(everyRaiderHurt(game)).toBe(true);
    expect(game.player).toMatchObject({ state: 'idle', invincible: 40 });
  });

  it('Firefly: rises, looses a swarm that stings every raider and bursts as a nova', () => {
    const game = startUltimate('firefly');
    const seen = watchUltimate(game);
    expect(seen.lowest).toBeLessThan(GROUND_Y - 20);
    expect(seen.kinds).toEqual(new Set(['firefly', 'burst']));
    expect(everyRaiderHurt(game)).toBe(true);
    expect(game.combo.count).toBeGreaterThan(10);
    expect(game.player).toMatchObject({ state: 'idle', y: GROUND_Y, airborne: false });
  });

  it('Antler: herds of spirit stags cross the whole screen from both edges', () => {
    const game = startUltimate('antler');
    const directions = new Set();
    const seen = watchUltimate(game, (current) => {
      current.summons.forEach((summon) => directions.add(summon.direction));
    });
    expect(seen.kinds).toEqual(new Set(['stag']));
    expect(directions).toEqual(new Set([1, -1]));
    expect(everyRaiderHurt(game)).toBe(true);
  });

  it('Blue: cuts and freezes every raider, then shatters all the ice at once', () => {
    const game = startUltimate('blue');
    let hpBeforeShatter = null;
    const seen = watchUltimate(game, (current, watched) => {
      if (watched.ticks === ULTIMATES.blue.shatterAt - 2) {
        hpBeforeShatter = raiders(current).map((raider) => raider.hp);
      }
    });
    expect(seen.frozen).toBe(3);
    expect(seen.kinds).toEqual(new Set(['ice', 'burst']));
    expect(raiders(game).every((raider) => !raider.frozen)).toBe(true);
    raiders(game).forEach((raider, i) => {
      expect(hpBeforeShatter[i] - raider.hp).toBe(ULTIMATES.blue.shatter.damage);
    });
  });

  it('Ember: flames roll out, the phoenix sweeps both ways and dives into an inferno', () => {
    const game = startUltimate('ember');
    const directions = new Set();
    const burning = new Set();
    const seen = watchUltimate(game, (current) => {
      for (const summon of current.summons) {
        if (summon.kind === 'phoenix') {
          directions.add(summon.direction);
        }

        if (summon.kind === 'burn') {
          burning.add(summon.target);
        }
      }
    });
    expect(seen.kinds).toEqual(new Set(['pillar', 'burn', 'phoenix', 'burst']));
    expect(directions).toEqual(new Set([1, -1]));
    expect(burning.size).toBe(3);
    raiders(game).forEach((raider) => {
      expect(raider.maxHp - raider.hp).toBeGreaterThanOrEqual(ULTIMATES.ember.inferno.damage);
    });
    expect(game.player).toMatchObject({ state: 'idle', invincible: 40 });
  });

  it('Bokator: a slam, a bare-handed rush of echoes that strike again, then they rise and pounce', () => {
    const game = startUltimate('bokator');
    const startX = game.player.x;
    const echoes = new Set();
    const lions = new Set();
    const bursts = [];
    const seen = watchUltimate(game, (current) => {
      for (const summon of current.summons) {
        if (summon.kind === 'echo') {
          echoes.add(summon);
        }

        if (summon.kind === 'lion') {
          lions.add(summon);
        }

        if (summon.kind === 'burst' && !bursts.includes(summon)) {
          bursts.push(summon);
        }
      }
    });
    expect(seen.kinds).toEqual(new Set(['echo', 'lion', 'burst']));
    const { slam, blow, echo, pounce, rush, pride } = ULTIMATES.bokator;
    // a gold echo for every blow of the rush, and a lion rising where each one stood
    expect(echoes.size).toBe(rush.length);
    expect(lions.size).toBe(pride.length);
    const echoXs = [...echoes].map((summon) => summon.x);
    [...lions].forEach((lion) => expect(echoXs).toContain(lion.flight[0][1]));
    // he rushes every raider, from either side, and they are all on the field together
    raiders(game).forEach((raider) => {
      expect(echoXs.some((x) => Math.abs(x - raider.x) < 120)).toBe(true);
    });
    expect(new Set([...echoes].map((summon) => summon.direction))).toEqual(new Set([1, -1]));
    const sprites = bursts.map((burst) => burst.sprite);
    expect(sprites.filter((sprite) => sprite === 'strike').length).toBeGreaterThanOrEqual(
      rush.length * 2,
    );
    expect(sprites.filter((sprite) => sprite === 'awaken')).toHaveLength(rush.length);
    expect(bursts.find((burst) => burst.sprite === 'gather').behind).toBe(true);
    // the ground breaks under his slam, then bigger where the pride lands ahead of him
    const [slamImpact, pounceImpact] = bursts.filter((burst) => burst.sprite === 'pounce');
    expect(Math.abs(slamImpact.x - startX)).toBeLessThan(30);
    expect(pounceImpact.x).toBe(heapAt(game.player.x, game.player.facing));
    expect(pounceImpact.scale).toBeGreaterThan(slamImpact.scale);
    raiders(game).forEach((raider) => {
      const least = slam.damage + blow.damage + echo.damage + pounce.damage;
      expect(raider.maxHp - raider.hp).toBeGreaterThanOrEqual(least);
    });
    // back where the rush started, on his feet, every echo woken
    expect(game.summons.filter((summon) => summon.kind === 'echo')).toEqual([]);
    expect(game.player.x).toBe(startX);
    expect(game.player).toMatchObject({ state: 'idle', invincible: 40, rush: null });
  });

  it('lasts as long as its timeline says, for every Shade', () => {
    for (const [hero, ult] of Object.entries(ULTIMATES)) {
      const game = startUltimate(hero);
      const seen = watchUltimate(game);
      // the finale's slow motion stretches the run by two ticks in three while it lasts
      expect(seen.ticks, hero).toBeGreaterThanOrEqual(ult.end - 1);
      expect(seen.ticks, hero).toBeLessThan(ult.end + 80);
    }
  });
});
