import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { isTurnedToStone } from '../../../src/sim/bosses/pair-state.js';
import { startRide } from '../../../src/sim/stage/ride.js';
import { enemySpriteFrame } from '../../../src/sim/enemy-animation.js';
import { SAMBOR_INDEX, arriveOnTerrace } from '../../support/lion-terrace.js';
import { stand } from '../../support/ride-game.js';
import { runTicks } from '../../support/test-game.js';

const { zones } = MISSIONS[SAMBOR_INDEX];
const GALLERY = zones.length - 2;

function boardTheHoist() {
  const { game } = arriveOnTerrace();
  const { exit, left } = zones[GALLERY];
  game.fighters = [game.player];
  Object.assign(game.stage, { zoneIndex: GALLERY, waveIndex: zones[GALLERY].waves.length - 1 });
  game.camera.x = left;
  stand(game, game.player, exit.x + exit.width / 2);
  startRide(game, exit);

  return { game, exit, lions: game.fighters.filter((fighter) => fighter.side === 'enemy') };
}

describe('the ride up to the Lion Terrace', () => {
  it('brings both lions into sight as stone, on their plinths, and never stirs them', () => {
    const { game, exit, lions } = boardTheHoist();

    expect(lions.map((lion) => lion.kind)).toEqual(['singha', 'singhaMoss']);

    for (let i = 0; i < exit.ride - 5; i++) {
      runTicks(game, 1);
      expect(lions.every(isTurnedToStone)).toBe(true);
      expect(lions.map(enemySpriteFrame)).toEqual([
        ['stone', 5],
        ['stone', 5],
      ]);
    }

    expect(lions.map((lion) => lion.x)).toEqual(zones.at(-1).pair.plinths);
  });

  it('sets the hero down clear of them, and they sleep on until they are met', () => {
    const { game, exit, lions } = boardTheHoist();
    runTicks(game, exit.ride + 60);

    expect(game.stage.zoneIndex).toBe(GALLERY + 1);
    expect(game.boss).toBeNull();
    expect(lions.every(isTurnedToStone)).toBe(true);
    expect(Math.abs(game.player.x - lions[0].x)).toBeGreaterThan(40);

    runTicks(game, zones.at(-1).waves[0].wakes);

    expect(game.boss).toBe(lions[0]);
    expect(game.fighters).toHaveLength(3);
  });
});
