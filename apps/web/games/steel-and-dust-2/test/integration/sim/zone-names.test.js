import { describe, expect, it } from 'vitest';
import { updateZones } from '../../../src/sim/stage/zones.js';
import { stand } from '../../support/ride-game.js';
import { routeGame } from '../../support/route-walker.js';
import { MISSIONS } from '../../../src/data/missions/index.js';

// what the banner says as the hero walks into the last zone of a road
function saidAtLast(theme) {
  const { zones } = MISSIONS.find((mission) => mission.theme === theme);
  const { game, zone } = routeGame(theme, zones.length - 1);
  game.fighters = game.fighters.filter(({ side }) => side === 'player');
  Object.assign(game, { arena: null, banner: null });
  stand(game, game.player, zone.at + 4);
  updateZones(game);

  return { said: game.banner?.text ?? null, zone };
}

describe('the name of a zone', () => {
  it('is shown where raiders come before its boss', () => {
    const { said, zone } = saidAtLast('banteaySreiDawn');

    expect(said).toBe(zone.label);
  });

  it('is left to the boss who has his zone to himself', () => {
    const { said, zone } = saidAtLast('angkorWat');

    expect(zone.waves).toHaveLength(1);
    expect(said).not.toBe(zone.label);
  });
});
