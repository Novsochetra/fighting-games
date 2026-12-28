import { describe, expect, it } from 'vitest';
import { DRUM } from '../../../../src/data/wall-soldiers.js';
import { walk } from '../../../../src/sim/brains/enemy/movement.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { WALL_CUES } from '../../../../src/sim/wall/drum.js';
import { ENEMY_MOVES } from '../../../../src/data/enemies/enemy-moves.js';
import { runTicks } from '../../../support/test-game.js';
import { createWallGame } from '../../../support/wall-game.js';

const MOVE = ENEMY_MOVES.wallBeat;

function beatOn(game, drummer) {
  for (const [isNow, play] of WALL_CUES) {
    if (isNow(MOVE, MOVE.drumBeat.at)) {
      play(game, drummer, MOVE);
    }
  }
}

function withDrummer(places) {
  const { game, heard } = createWallGame(places);
  const at = (ahead) => ({ x: game.player.x + ahead, y: game.player.y });
  const drummer = spawnRaiderAt(game, 'stonedrum', at(120));

  return { game, heard, at, drummer };
}

describe("the drummer's beat", () => {
  it('quickens the soldiers in reach and no raider', () => {
    const { game, heard, at, drummer } = withDrummer();
    const near = spawnRaiderAt(game, 'stonespear', at(60));
    const far = spawnRaiderAt(game, 'stonespear', at(120 + DRUM.reach + 20));
    const raider = spawnRaiderAt(game, 'knife', at(100));
    beatOn(game, drummer);

    expect(near.quickened).toBe(DRUM.quick);
    expect([far, raider, drummer].map(({ quickened }) => quickened ?? 0)).toEqual([0, 0, 0]);
    expect(heard).toContain('boom');
    expect(drummer.beatAt).toBe(game.tickCount);
  });

  it('has him walk faster and strike again sooner while it is in him, and dies away', () => {
    const { game, at } = withDrummer();
    const [plain, quick] = [60, 200].map((ahead) => spawnRaiderAt(game, 'stonespear', at(ahead)));
    quick.quickened = DRUM.quick;
    for (const soldier of [plain, quick]) {
      soldier.ai.cooldown = 50;
      walk(soldier, 1, 1);
    }

    expect(Math.abs(quick.vx)).toBeCloseTo(Math.abs(plain.vx) * DRUM.speed);

    runTicks(game, 10);
    expect(plain.ai.cooldown).toBe(40);
    expect(quick.ai.cooldown).toBe(30);
    expect(quick.quickened).toBe(DRUM.quick - 10);
  });

  it('wakes one more from the wall on every fourth, while few stand', () => {
    const { game, drummer } = withDrummer([
      { kind: 'stonespear', ahead: 100 },
      { kind: 'stoneshield', ahead: 140 },
    ]);
    const standing = () => game.fighters.filter(({ def }) => def.goesHome).length;
    for (let i = 1; i < DRUM.calls; i++) {
      beatOn(game, drummer);
    }

    expect(standing()).toBe(1);
    beatOn(game, drummer);
    expect(standing()).toBe(2);
  });

  it('calls nobody once enough of them stand', () => {
    const { game, at, drummer } = withDrummer([{ kind: 'stonespear', ahead: 100 }]);
    for (let i = 1; i < DRUM.most; i++) {
      spawnRaiderAt(game, 'stonespear', at(40 * i));
    }

    for (let i = 0; i < DRUM.calls; i++) {
      beatOn(game, drummer);
    }

    expect(game.wallPlaces[0].state).toBe('asleep');
  });

  it('strikes nobody and warns of no blow', () => {
    expect(MOVE).toMatchObject({ damage: 0, hitbox: null, calm: true });
  });
});
