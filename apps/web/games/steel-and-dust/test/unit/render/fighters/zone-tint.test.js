import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { zoneEnemyTint } from '../../../../src/render/fighters/zone-tint.js';

const mission = MISSIONS[0];
const [zone] = mission.zones;
const game = { missionIndex: 0 };
const themes = { [mission.theme]: { tints: { moonlit: 'slateblue' } } };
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
});
