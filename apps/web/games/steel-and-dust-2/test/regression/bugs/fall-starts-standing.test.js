import { describe, expect, it } from 'vitest';
import { poseForState } from '../../../src/sim/pose/pose-for-state.js';
import { clearedZoneGame, stand } from '../../support/ride-game.js';
import { runTicks } from '../../support/test-game.js';

// Bug: on the tick a floor gave way under the heroes they were put in the air after their pose for that
// tick was made, so for one picture they stood at ease over the open hole. Mended on this road only
// (`dropPose`), as every other one is to play as it did
describe('the tick a floor gives way', () => {
  it('shows the hero falling already', () => {
    const { game, exit } = clearedZoneGame('fall', { theme: 'preahKhan' });
    stand(game, game.player, exit.x + exit.width / 2);
    while (!(game.stage.exit?.time >= exit.brace)) {
      runTicks(game, 1);
    }

    expect(game.player.state).toBe('air');
    expect(game.player.pose).toEqual(poseForState(game.player));
  });
});
