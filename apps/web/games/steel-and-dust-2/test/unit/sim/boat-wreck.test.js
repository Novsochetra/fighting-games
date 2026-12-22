import { describe, expect, it } from 'vitest';
import { LAKE } from '../../../src/data/boats.js';
import { BOAT_WRECK } from '../../../src/data/lake-hazards.js';
import { hitRaiderBoat, sinkRaiderBoat } from '../../../src/sim/hazards/boat-wreck.js';
import { dropBomb, updateBombs } from '../../../src/sim/hazards/gyro-bombs.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { updateRaiderBoat } from '../../../src/sim/hazards/raider-boats.js';
import { createChaseGame } from '../../support/lake-game.js';

function boatAlongside() {
  const { game } = createChaseGame();
  launchRaiderBoat(game, { kind: 'grunt', side: 1 });
  const boat = game.boats.at(-1);
  const [raider] = boat.raiders;
  for (let i = 0; i < 200 && boat.state === 'racing'; i++) {
    updateRaiderBoat(game, boat);
  }

  return { game, boat, raider };
}

function waitOut(game, boat, ticks) {
  for (let i = 0; i < ticks; i++) {
    updateRaiderBoat(game, boat);
  }
}

describe("a raiders' engine boat", () => {
  it('takes three blows to sink, each counted once a swing', () => {
    const { game, boat } = boatAlongside();

    hitRaiderBoat(game, boat);
    hitRaiderBoat(game, boat);
    expect(boat.hits).toBe(1);

    waitOut(game, boat, BOAT_WRECK.cooldown);
    hitRaiderBoat(game, boat);
    waitOut(game, boat, BOAT_WRECK.cooldown);
    expect(boat.state).not.toBe('sinking');
    hitRaiderBoat(game, boat);

    expect(boat.state).toBe('sinking');
    expect(game.score).toBeGreaterThanOrEqual(BOAT_WRECK.bonus);
  });

  it('takes its deck away as it sinks, and the raiders on it into the lake', () => {
    const { game, boat, raider } = boatAlongside();
    Object.assign(raider, { x: boat.x + 20, y: boat.y, airborne: false, state: 'idle' });

    sinkRaiderBoat(game, boat);
    expect(game.terrain.platforms).not.toContain(boat);
    expect(raider.state).toBe('ko');
    expect(raider.y).toBe(LAKE.level);
  });

  it('settles under the swell and is gone', () => {
    const { game, boat } = boatAlongside();
    sinkRaiderBoat(game, boat);

    waitOut(game, boat, Math.ceil(BOAT_WRECK.under / BOAT_WRECK.sinkSpeed) + 1);
    expect(boat.gone).toBe(true);
  });

  it('goes down at once under a bomb', () => {
    const { game, boat } = boatAlongside();
    game.fighters = [game.player];
    dropBomb(game, { x: boat.x + boat.width / 2, y: boat.y - 30 });
    game.lakeRaid.bombs[0].vx = 0;

    for (let i = 0; i < 40 && game.lakeRaid.bombs.length; i++) {
      updateBombs(game);
    }

    expect(boat.state).toBe('sinking');
  });
});
