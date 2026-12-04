import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { isRiding } from '../../../../src/sim/stage/exits.js';
import { clearedZoneGame, hasExit, stand } from '../../../support/ride-game.js';
import { runTicks } from '../../../support/test-game.js';

// a road with rides of both kinds runs every case; one with lifts only (or falls only) runs its own
describe.skipIf(!hasExit('lift'))('a cleared zone that ends in a lift', () => {
  it('holds the camera on its last screen and waits for every hero to stand on the exit', () => {
    const { game, zone, exit } = clearedZoneGame('lift');

    runTicks(game, 120);

    expect(game.arena).toEqual({ left: zone.right - VIEW_WIDTH, right: zone.right });
    expect(game.stage.exit.phase).toBe('wait');

    stand(game, game.player, exit.x + exit.width / 2);
    runTicks(game, 2);

    expect(isRiding(game)).toBe(true);
  });

  it('carries the heroes over at once and lets nothing fight on the way', () => {
    const { game, exit } = clearedZoneGame('lift');
    const before = exit.x + exit.width / 2;
    stand(game, game.player, before);
    const hp = game.player.hp;

    runTicks(game, 2);
    const ride = game.stage.exit;

    expect(game.player.x).toBe(before + exit.shift);
    expect(game.camera.x).toBe(exit.toCameraX);
    expect(game.arena).toBeNull();
    expect(game.fighters).toEqual([game.player]);

    runTicks(game, ride.length / 2);

    expect(game.player.hp).toBe(hp);
    expect(game.player.x).toBe(before + exit.shift);
  });
});

describe.skipIf(!hasExit('fall'))('a cleared zone whose floor gives way', () => {
  it('lands the heroes in the next zone and never lets the camera back down the road', () => {
    const { game, exit } = clearedZoneGame('fall');
    const zoneIndex = game.stage.zoneIndex;
    stand(game, game.player, exit.x + 10);

    runTicks(game, exit.ride + 2);

    expect(game.stage.exit).toBeNull();
    expect(game.stage.zoneIndex).toBe(zoneIndex + 1);
    expect(game.player.airborne).toBe(false);
    expect(game.player.state).toBe('idle');

    game.player.x -= 200;
    runTicks(game, 60);

    expect(game.camera.x).toBeGreaterThanOrEqual(exit.toCameraX);
  });

  it('drops the heroes into their fall once the floor has braced', () => {
    const { game, exit } = clearedZoneGame('fall');
    stand(game, game.player, exit.x + 10);

    runTicks(game, exit.brace);

    expect(game.player.state).toBe('idle');

    runTicks(game, 3);

    expect(game.player).toMatchObject({ state: 'air', airborne: true });
  });
});
