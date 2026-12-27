import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import {
  PREAH_KHAN as BACKDROP,
  PREAH_KHAN_ZONES,
} from '../../../src/data/backdrops/preah-khan.js';
import { SHARED_DRESS } from '../../../src/data/backdrops/preah-khan-shared-pieces.js';
import { PREAH_KHAN_FX } from '../../../src/data/backdrops/preah-khan-weather.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { BREAKABLE_KINDS } from '../../../src/data/lake-hazards.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { PREAH_KHAN } from '../../../src/data/missions/specs/23-preah-khan.js';
import {
  COVERS,
  HIDE_SHADOW_TELL,
  tellOf,
} from '../../../src/data/missions/specs/23-preah-khan-tells.js';
import { clearOfThumbs } from '../../../src/sim/fighters/arena-bounds.js';

const mission = MISSIONS.find((one) => one.theme === 'preahKhan');
const specs = PREAH_KHAN.zones;
const hidingIn = (spec) => (spec.waves ?? []).filter((wave) => wave.ambush === 'hide');
const menOf = ({ kinds = [], standing = [] }) => [...kinds, ...standing.map(([kind]) => kind)];
const menIn = ({ waves = [] }) => waves.flatMap(menOf);
const zone = (scene) => specs.find((spec) => spec.scene === scene);

// the frame of a pot broken off its own foot, which stays where it stood
const LEFT_STANDING = 29;

const twice = (names) => names.filter((name, i) => names.indexOf(name) !== i);

describe("Preah Khan's covers and ambushes", () => {
  it('are each big enough for a raider to crouch behind', () => {
    for (const [piece, { width, height }] of Object.values(COVERS)) {
      expect(width, piece).toBeGreaterThanOrEqual(30);
      expect(height, piece).toBeGreaterThanOrEqual(36);
    }
  });

  it('hide every ambush behind a cover of its own zone, what he carries or his shadow giving it away', () => {
    for (const spec of specs) {
      const covers = (spec.covers ?? []).map(([at]) => at);
      for (const wave of hidingIn(spec)) {
        expect(covers, spec.label).toContain(wave.cover);
        expect(wave.tell, `the sign of ${wave.kinds[0]}`).toBeDefined();
        expect([tellOf(wave.kinds[0]), HIDE_SHADOW_TELL]).toContain(wave.tell);
      }
    }
  });
});

describe('the road of Preah Khan', () => {
  it('meets each of its three raiders on foot and on the carts, and has no crowded zone', () => {
    for (const kind of ['runner', 'hauler', 'shield']) {
      expect(menIn(zone('baray')), kind).toContain(kind);
      expect([...menIn(zone('wall')), ...menIn(zone('gallery'))], kind).toContain(kind);
    }

    expect(specs.map((spec) => menIn(spec).length)).toEqual([16, 13, 15, 15, 0, 0]);
    // the wall and the galleries end on a peak, but for those who play on Easy
    const more = (label) =>
      (zone(label).waves ?? []).flatMap(({ fromNormal = {} }) => menOf(fromNormal));
    expect(more('wall')).toEqual(['runner']);
    expect(more('gallery')).toEqual(['hauler', 'sentry']);
  });

  it('keeps each lake zone its own until the boat has landed, with a last wave of nobody', () => {
    for (const spec of specs.filter(({ lake }) => lake)) {
      const last = spec.waves[spec.waves.length - 1];

      expect(last.kinds, spec.label).toEqual([]);
      expect(last.at, spec.label).toBeGreaterThan(spec.lake[1] - 120);
    }
  });

  it('breaks nothing its own sheet does not hold, and leaves no shards lying on a lake', () => {
    const { water } = mission.terrain;
    const footStays = ({ look }) => look?.[1] === LEFT_STANDING;
    for (const thing of mission.breakables) {
      const { x, kind, aboard } = thing;
      const overWater = water.some((span) => x >= span.from && x < span.to);
      expect(BREAKABLE_KINDS[kind], kind).toBeDefined();
      expect(overWater, `${kind} at ${x}`).toBe(Boolean(aboard) || footStays(thing));
    }
  });

  it('posts no thrower under the buttons of a phone on a screen that is shut', () => {
    const shut = specs.flatMap(({ waves = [] }) => waves.filter(({ lockAt }) => lockAt));
    expect(shut.length).toBeGreaterThan(0);

    for (const { lockAt, standing = [], fromNormal = {} } of shut) {
      const screen = { camera: { x: lockAt }, arena: { left: lockAt, right: lockAt + VIEW_WIDTH } };
      const posted = [...standing, ...(fromNormal.standing ?? [])];
      for (const [kind, x] of posted.filter(([one]) => ENEMY_TYPES[one].ranged)) {
        expect(clearOfThumbs(screen, x), `${kind} at ${x}`).toBe(x);
      }
    }
  });

  it('ends with Krut, who is calmed and not killed', () => {
    expect(mission.zones.at(-1).boss).toBe('krut');
    expect(ENEMY_TYPES.krut.yields).toBeDefined();
    expect(ENEMY_TYPES.krut.hp).toBeGreaterThan(ENEMY_TYPES.khan.hp);
  });
});

// the zones' tables are laid over each other, where a second picture of one name would hide the first
describe("the names its zones' files bring together", () => {
  const zones = Object.values(PREAH_KHAN_ZONES);
  const namesOf = (kind) => zones.flatMap((one) => Object.keys(one[kind] ?? {}));

  it('are one picture each on the whole road', () => {
    expect(twice([...Object.keys(SHARED_DRESS), ...namesOf('dress')])).toEqual([]);
    expect(twice(namesOf('decks'))).toEqual([]);
    expect(twice(namesOf('rides'))).toEqual([]);
    expect(twice(BACKDROP.fx)).toEqual([]);
    expect(BACKDROP.fx).toEqual(expect.arrayContaining(PREAH_KHAN_FX));
  });

  it('are the scenes its zones ask for, and a ride for the fall', () => {
    expect(Object.keys(BACKDROP.scenes)).toEqual(specs.map(({ scene }) => scene));
    for (const { exit } of specs.filter((spec) => spec.exit)) {
      expect(BACKDROP.rides[exit.art]).toBeDefined();
    }
  });
});
