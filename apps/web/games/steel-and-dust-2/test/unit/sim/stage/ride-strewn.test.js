import { describe, expect, it } from 'vitest';
import { clearedZoneGame, stand } from '../../../support/ride-game.js';
import { runTicks } from '../../../support/test-game.js';

function landedFrom(kind, options) {
  const { game, exit } = clearedZoneGame(kind, options);
  stand(game, game.player, exit.x + exit.width / 2);
  const zone = game.stage.zoneIndex;
  for (let tick = 0; tick < 600 && game.stage.zoneIndex === zone; tick++) {
    runTicks(game, 1);
  }

  return { game, zone };
}

describe('the stones of a floor that fell', () => {
  it('are kept by the stage where an exit leaves them (`leavesStones`)', () => {
    const { game, zone } = landedFrom('fall', { theme: 'preahKhan' });

    expect(game.stage.zoneIndex).toBe(zone + 1);
    expect(game.stage.strewn.ride.leavesStones).toBe(true);
    expect(game.stage.strewn.at).toBeLessThanOrEqual(game.tickCount);
  });

  it('are nothing to a ride that leaves none', () => {
    expect(landedFrom('lift').game.stage.strewn).toBeUndefined();
  });
});
