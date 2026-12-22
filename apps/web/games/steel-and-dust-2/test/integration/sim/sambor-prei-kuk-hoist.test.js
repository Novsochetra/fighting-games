import { describe, expect, it } from 'vitest';
import { startCoop } from '../../../src/sim/coop/partner.js';
import { isRiding, openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { stand } from '../../support/ride-game.js';
import { SAMBOR, zoneOf } from '../../support/sambor-route.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const GALLERY = zoneOf('gallery');
// how near a hero may come to the edge of the screen a fight is locked to
const SCREEN_EDGE = 6;

// the Gallery cleared, both heroes on its hoist, each so far from the deck's left end
function bothAboard(player, partner) {
  const game = createTestGame();
  startCoop(game, 'ember');
  selectMission(game, SAMBOR.index);
  startPlay(game);
  game.gateRun = null;

  const zone = SAMBOR.zones[GALLERY];
  Object.assign(game.stage, { zoneIndex: GALLERY, waveIndex: zone.waves.length - 1 });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  openExit(game, zone);
  game.camera.x = zone.exit.fromCameraX;

  stand(game, game.player, zone.exit.x + player);
  stand(game, game.partner, zone.exit.x + partner);
  runTicks(game, 2);

  return { game, exit: zone.exit, terrace: SAMBOR.zones[GALLERY + 1] };
}

describe('the hoist out of the Gallery, for two heroes', () => {
  it.each([
    ['one in its middle, one by its right post', 48, 78],
    ['one by its left post, one by its right', 32, 86],
    ['the other way round', 86, 32],
  ])('goes up with %s', (_, player, partner) => {
    const { game } = bothAboard(player, partner);

    expect(isRiding(game)).toBe(true);
  });

  it('sets both down on the terrace, clear of the screen edge and of its stone', () => {
    const { game, exit, terrace } = bothAboard(32, 86);
    runTicks(game, exit.ride + 1);

    expect(game.stage.exit).toBeNull();

    for (const hero of [game.player, game.partner]) {
      expect(hero.x).toBeGreaterThanOrEqual(terrace.left + SCREEN_EDGE);
      expect(hero.y).toBe(groundAt(game.terrain, hero.x));
      expect(hero.airborne).toBe(false);
    }
  });

  it('waits for one who stands where its deck comes up outside the terrace', () => {
    const { game, exit, terrace } = bothAboard(48, 20);

    expect(exit.x + 20 + exit.shift).toBeLessThan(terrace.left);
    expect(isRiding(game)).toBe(false);
  });
});
