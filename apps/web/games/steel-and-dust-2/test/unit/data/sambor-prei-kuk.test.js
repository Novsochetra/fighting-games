import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { DOVE_TELL, MOTH_TELL } from '../../../src/data/missions/specs/22-sambor-prei-kuk-tells.js';
import { SAMBOR_PREI_KUK } from '../../../src/data/missions/specs/22-sambor-prei-kuk.js';

const mission = MISSIONS.find((one) => one.theme === 'samborPreiKuk');
const specs = SAMBOR_PREI_KUK.zones;
const hidingIn = (spec) => (spec.waves ?? []).filter((wave) => wave.ambush === 'hide');
const kindsIn = (spec) =>
  (spec.waves ?? []).flatMap((wave) => [
    ...(wave.kinds ?? wave),
    ...(wave.standing ?? []).map(([kind]) => kind),
  ]);

describe("Sambor Prei Kuk's covers and ambushes", () => {
  it('hide every ambush behind a cover of its own zone, a dove or, under the ground, a moth giving it away', () => {
    specs.forEach((spec) => {
      const tell = spec.label === 'The Dig' ? MOTH_TELL : DOVE_TELL;
      const covers = (spec.covers ?? []).map(([at]) => at);
      for (const wave of hidingIn(spec)) {
        expect(covers, spec.label).toContain(wave.cover);
        expect(wave.tell).toBe(tell);
      }
    });
  });

  it('leave a cover empty here and there, so the player never knows which one hides a raider', () => {
    const empty = specs.flatMap((spec) => {
      const hiding = hidingIn(spec).map((wave) => wave.cover);

      return (spec.covers ?? []).filter(([at]) => !hiding.includes(at));
    });

    expect(empty.length).toBeGreaterThanOrEqual(2);
  });
});

describe('What Sambor Prei Kuk leaves about to break', () => {
  const SCREEN = 384;
  // how far either side of its foot a leaning tower hides whatever stands behind it
  const TOWER = 40;

  it('is never the same thing twice on one screen, nor more than four things', () => {
    for (const { label, breakables = [] } of specs) {
      for (const [at] of breakables) {
        const near = breakables.filter(([other]) => other >= at && other < at + SCREEN);
        const kinds = near.map(([, kind]) => kind);

        expect(kinds.length, `${label} from ${at}`).toBeLessThanOrEqual(4);
        expect(kinds, `${label} from ${at}`).toEqual([...new Set(kinds)]);
      }
    }
  });

  it('is in plain sight, not behind a leaning tower or a raider at his post', () => {
    for (const { label, breakables = [], topples = [], waves = [] } of specs) {
      const towers = topples.filter(({ look }) => look !== 'tree').map(({ at }) => at - TOWER / 2);
      const posts = waves.flatMap(({ standing = [] }) => standing.map(([, at]) => at));
      for (const [at] of breakables) {
        expect(Math.min(...towers.map((x) => Math.abs(x - at))), label).toBeGreaterThan(TOWER);
        expect(Math.min(...posts.map((x) => Math.abs(x - at))), label).toBeGreaterThan(16);
      }
    }
  });
});

describe("Sambor Prei Kuk's road", () => {
  it('meets its own three raiders before the Dig, and every one of them again under the temple', () => {
    const own = ['hodman', 'shorer', 'hauler'];
    const above = new Set(specs.slice(0, 5).flatMap(kindsIn));
    const below = new Set(specs.slice(5, 7).flatMap(kindsIn));

    for (const kind of own) {
      expect(above.has(kind), kind).toBe(true);
      expect(below.has(kind), kind).toBe(true);
    }
  });

  it('gives him a bridge of his own to fell in four zones, never the only way on', () => {
    const bridges = specs.filter((spec) => (spec.topples ?? []).some((topple) => topple.deck));

    expect(bridges.map((spec) => spec.scene)).toEqual(['forest', 'moat', 'ravine', 'fig']);
    expect(mission.terrain.water.every((span) => span.lake)).toBe(true);
  });

  it('ends with the lions, a boss of its own', () => {
    expect(mission.zones.at(-1).boss).toBe('singha');
    expect(ENEMY_TYPES.singha.boss).toBe(true);
  });
});
