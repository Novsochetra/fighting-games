import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { cameraTarget } from '../../../src/sim/stage/camera.js';
import { isRiding } from '../../../src/sim/stage/exits.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { clearedZoneGame, hasExit, stand } from '../../support/ride-game.js';
import { runTicks } from '../../support/test-game.js';

describe.skipIf(!hasExit('lift'))('a ride between two zones, for two heroes', () => {
  it('waits until both heroes stand on the deck, then carries both', () => {
    const { game, exit } = clearedZoneGame('lift', { partner: 'ember' });
    stand(game, game.player, exit.x + 20);
    runTicks(game, 60);

    expect(isRiding(game)).toBe(false);

    stand(game, game.partner, exit.x + 60);
    runTicks(game, 2);

    expect(isRiding(game)).toBe(true);
    expect(game.partner.x).toBe(exit.x + 60 + exit.shift);

    runTicks(game, exit.ride);

    const deck = exit.x + exit.shift + exit.width / 2;
    for (const hero of [game.player, game.partner]) {
      expect(hero.y).toBe(groundAt(game.terrain, deck));
      expect(hero.airborne).toBe(false);
    }
  });

  it('lands the heroes on the next zone deck, the camera on the arrival screen', () => {
    const { game, exit } = clearedZoneGame('lift');
    stand(game, game.player, exit.x + 40);
    runTicks(game, exit.ride + 2);

    expect(game.player.x - game.camera.x).toBe(exit.x + 40 + exit.shift - exit.toCameraX);
    expect(GROUND_Y - game.player.y).toBe(GROUND_Y - groundAt(game.terrain, game.player.x));
  });
});

describe.skipIf(!hasExit('lift'))('the camera after a ride', () => {
  it('holds the screen the heroes rode into until they walk off the spot they landed on', () => {
    const { game, exit } = clearedZoneGame('lift');
    stand(game, game.player, exit.x + 40);
    runTicks(game, exit.ride + 2);
    const landed = game.camera.x;
    const spot = game.player.x;

    stand(game, game.player, spot + 12);
    runTicks(game, 30);

    expect(cameraTarget(game)).not.toBe(landed);
    expect(game.camera.x).toBe(landed);
    expect(game.stage.landed).toBe(spot);

    stand(game, game.player, spot + 80);
    runTicks(game, 30);

    expect(game.stage.landed).toBeNull();
    expect(game.camera.x).not.toBe(landed);
  });
});

describe('roads without rides', () => {
  it('lay no exit on any zone', () => {
    const plain = MISSIONS.filter((mission) => !mission.zones.some((zone) => zone.tiles));

    expect(plain.flatMap((mission) => mission.zones).some((zone) => zone.exit)).toBe(false);
  });
});
