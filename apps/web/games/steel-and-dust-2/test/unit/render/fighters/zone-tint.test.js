import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import {
  bossRimOf,
  enemyTintOf,
  heroTintOf,
  zoneEnemyTint,
} from '../../../../src/render/fighters/zone-tint.js';

const mission = MISSIONS[0];
const [zone] = mission.zones;
const game = { missionIndex: 0 };
const themes = { [mission.theme]: { tints: { moonlit: 'slateblue', brass: 'peru' } } };
const viewWith = (enemyTint) => ({
  backdrops: { [mission.theme]: { zoneScenes: { byName: { [zone.scene]: { enemyTint } } } } },
});

describe("a zone's light laid over its raiders", () => {
  it("takes the road's own colour and its alpha for whoever stands in the zone", () => {
    const view = viewWith(['moonlit', 0.3]);

    expect(zoneEnemyTint(game, view, zone.left + 10, themes)).toEqual({
      color: 'slateblue',
      alpha: 0.3,
    });
  });

  it('is nothing where the scene names none, or names a colour the road has not', () => {
    expect(zoneEnemyTint(game, viewWith(null), zone.left + 10, themes)).toBeNull();
    expect(zoneEnemyTint(game, viewWith(['dusk', 0.3]), zone.left + 10, themes)).toBeNull();
  });

  it('may lay its colour on keeping their shading, rather than multiply it', () => {
    const view = viewWith(['moonlit', 0.7, 'color']);

    expect(zoneEnemyTint(game, view, zone.left + 10, themes)).toEqual({
      color: 'slateblue',
      alpha: 0.7,
      blend: 'color',
    });
  });
});

describe('a zone whose light takes the outline off its raiders', () => {
  it('gives it back in a colour of its own', () => {
    const view = viewWith(['moonlit', 0.3, 'screen', 'brass']);

    expect(zoneEnemyTint(game, view, zone.left + 10, themes)).toEqual({
      color: 'slateblue',
      alpha: 0.3,
      blend: 'screen',
      rim: 'peru',
    });
  });
});

describe("a zone's raiders lit apart from its boss", () => {
  const view = {
    backdrops: {
      [mission.theme]: {
        zoneScenes: {
          byName: {
            [zone.scene]: {
              enemyTint: ['brass', 0.5, 'color'],
              raiderTint: ['moonlit', 0.35, 'screen'],
            },
          },
        },
      },
    },
  };
  const at = (boss) => ({ x: zone.left + 10, def: { boss } });

  it("lifts the raiders in their own tint and leaves the boss in the zone's", () => {
    expect(enemyTintOf(game, view, at(false), themes)).toEqual({
      color: 'slateblue',
      alpha: 0.35,
      blend: 'screen',
    });
    expect(enemyTintOf(game, view, at(true), themes)).toEqual({
      color: 'peru',
      alpha: 0.5,
      blend: 'color',
    });
  });

  it("tints raiders with the zone's own where it names none for them", () => {
    expect(enemyTintOf(game, viewWith(['moonlit', 0.3]), at(false), themes)).toEqual({
      color: 'slateblue',
      alpha: 0.3,
    });
  });
});

describe("a zone's raiders down in its sunk places", () => {
  const sunkTint = { tint: ['brass', 0.6], rim: 'moonlit', spans: [[100, 200]] };
  const view = {
    backdrops: {
      [mission.theme]: {
        zoneScenes: { byName: { [zone.scene]: { enemyTint: ['moonlit', 0.3], sunkTint } } },
      },
    },
  };
  const raider = (offset, y, boss = false) => ({ x: zone.left + offset, y, def: { boss } });

  it('are set off the rock behind them, outlined, at or under the road line inside a span', () => {
    const outlined = { color: 'peru', alpha: 0.6, rim: 'slateblue' };

    expect(enemyTintOf(game, view, raider(150, GROUND_Y + 16), themes)).toEqual(outlined);
    expect(enemyTintOf(game, view, raider(200, GROUND_Y), themes)).toEqual(outlined);
  });

  it("keep the zone's own tint over the span on a bridge, past it, or as its boss", () => {
    const own = { color: 'slateblue', alpha: 0.3 };

    expect(enemyTintOf(game, view, raider(150, GROUND_Y - 32), themes)).toEqual(own);
    expect(enemyTintOf(game, view, raider(240, GROUND_Y + 16), themes)).toEqual(own);
    expect(enemyTintOf(game, view, raider(150, GROUND_Y + 16, true), themes)).toEqual(own);
  });
});

describe('a hero struck where all round him is white water', () => {
  const viewOf = (scene) => ({
    backdrops: { [mission.theme]: { zoneScenes: { byName: { [zone.scene]: scene } } } },
  });
  const struck = { x: zone.left + 10, flashTime: 4 };

  it('has a line of light round him for as long as the blow lights him up', () => {
    const view = viewOf({ hitRim: 'brass' });

    expect(heroTintOf(game, view, struck, themes)).toEqual({ rim: 'peru' });
    expect(heroTintOf(game, view, { ...struck, flashTime: 0 }, themes)).toBeNull();
  });

  it('has a paler one while he stands with another hero, both of them dark', () => {
    const view = viewOf({ hitRim: 'moonlit', crowdRim: 'brass' });
    const [player, partner] = [10, 14].map((aside) => ({ x: zone.left + aside, y: 136 }));
    const both = { ...game, player, partner, fighters: [player, partner] };

    expect(heroTintOf(both, view, player, themes)).toEqual({ rim: 'peru' });
    expect(heroTintOf(both, view, { ...player, flashTime: 4 }, themes)).toEqual({
      rim: 'slateblue',
    });
    partner.x += 60;
    expect(heroTintOf(both, view, player, themes)).toBeNull();
  });

  it('is lit up as everywhere else where the scene names none', () => {
    expect(heroTintOf(game, viewOf({}), struck, themes)).toBeNull();
  });
});

describe('a low sun behind the fight', () => {
  const scene = { bossRim: { color: 'sunRim', sun: 276 } };
  const view = {
    backdrops: { [mission.theme]: { zoneScenes: { byName: { [zone.scene]: scene } } } },
  };
  const rimAt = (at, def = { boss: true }) =>
    bossRimOf(game, view, { def, x: zone.left + at })?.side ?? null;

  it('draws its thread on the side of the boss that looks to it', () => {
    expect([rimAt(100), rimAt(320)]).toEqual([1, -1]);
    expect(bossRimOf(game, view, { def: { boss: true }, x: zone.left }).color).toBe(
      FX_COLORS.sunRim,
    );
  });

  it('draws none on a raider, nor in a zone that names none', () => {
    expect(rimAt(100, {})).toBeNull();
    expect(bossRimOf(game, viewWith(null), { def: { boss: true }, x: zone.left })).toBeNull();
  });
});

describe('raiders where the sun is nearly gone', () => {
  const at = (boss = false) => ({ x: zone.left + 10, def: { boss } });
  const viewOf = (scene, raiders = { tint: ['moonlit', 0.12], rim: 'brass' }) => ({
    backdrops: {
      [mission.theme]: {
        eclipse: { zones: { [zone.scene]: { raiders } } },
        zoneScenes: { byName: { [zone.scene]: scene } },
      },
    },
  });

  it('stand in the tint of the eclipse, rimmed by the last of its light', () => {
    expect(enemyTintOf(game, viewOf({}), at(), themes)).toEqual({
      color: 'slateblue',
      alpha: 0.12,
      rim: 'peru',
    });
  });

  it("leave their boss, and the raiders of a zone it does not name, in the zone's own light", () => {
    const own = { color: 'peru', alpha: 0.5 };
    const scene = { enemyTint: ['brass', 0.5] };

    expect(enemyTintOf(game, viewOf(scene), at(true), themes)).toEqual(own);
    expect(enemyTintOf(game, viewOf(scene, null), at(), themes)).toEqual(own);
  });

  it("take the tint the zone's scene names for them before it", () => {
    const view = viewOf({ raiderTint: ['brass', 0.35] });

    expect(enemyTintOf(game, view, at(), themes)).toEqual({
      color: 'peru',
      alpha: 0.35,
      rim: 'peru',
    });
  });
});
