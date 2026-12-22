import { describe, expect, it } from 'vitest';
import {
  DRIFT_RISE,
  FLOTSAM,
  startFloodDrift,
  sunkShare,
  updateFloodDrift,
} from '../../../src/sim/hazards/flood-drift.js';
import { ROAD, yeakGame } from '../../support/yeak-game.js';

const STONES = [
  [28, 0],
  [28, 16],
  [60, 16],
  [60, 0],
  [236, 0],
  [236, 16],
];

// the flood standing four pixels over the road
const FLOODED = [{ from: -999, to: 999, level: ROAD - 4, zone: 0, joined: {} }];

function drifting({ ticks, floods, ...options }) {
  const { game } = yeakGame(options);
  Object.assign(game.terrain, floods && { floods });
  startFloodDrift(game);
  for (let i = 0; i < ticks; i++) {
    updateFloodDrift(game);
  }

  return game;
}

describe('what the high water carries over the causeway', () => {
  it('comes a while after the water, in over the left edge of an open road', () => {
    expect(drifting({ ticks: 100 }).floodDrift.pieces).toEqual([]);
    const [piece] = drifting({ ticks: 152 }).floodDrift.pieces;

    expect(piece.x).toBeLessThan(0);
    expect(piece.y).toBe(ROAD);
  });

  it('or up at the foot of the stone that stands on that side, and stops at the next', () => {
    const game = drifting({ ticks: 152, ground: STONES, floods: FLOODED });
    const [piece] = game.floodDrift.pieces;
    expect(piece.x - FLOTSAM[piece.kind].halfWidth).toBeGreaterThanOrEqual(60);

    for (let i = 0; i < 200; i++) {
      updateFloodDrift(game);
      expect(piece.x + FLOTSAM[piece.kind].halfWidth).toBeLessThan(240);
    }

    expect(game.floodDrift.pieces).toEqual([]);
  });

  it('strikes a hero in its way once, and one who has jumped it not at all', () => {
    for (const [y, blows] of [
      [ROAD, 1],
      [ROAD - 30, 0],
    ]) {
      const game = drifting({ ticks: 151 });
      const { hp } = game.player;
      let times = 0;
      for (let i = 0; i < 200; i++) {
        const before = game.player.hp;
        Object.assign(game.player, { y, state: 'idle', invincible: 0 });
        updateFloodDrift(game);
        times += game.player.hp < before ? 1 : 0;
      }

      expect(times, `feet on ${y}`).toBe(blows);
      expect(game.player.hp < hp).toBe(blows > 0);
    }
  });

  it('hurries the flood he struck up to where it is going, and no further', () => {
    const flood = { ...FLOODED[0], level: 180, target: 170, surge: null };
    const game = drifting({ ticks: 10, floods: [flood] });
    expect(flood.level).toBeCloseTo(178.4);

    for (let i = 0; i < 100; i++) {
      updateFloodDrift(game);
    }

    expect(flood.level).toBe(170);
  });

  it('starts once, however often he strikes the flood, and stops with the fight', () => {
    const game = drifting({ ticks: 40 });
    const { floodDrift } = game;
    startFloodDrift(game);
    expect(game.floodDrift).toBe(floodDrift);

    game.lootTime = 1;
    for (let i = 0; i < 400; i++) {
      updateFloodDrift(game);
    }

    expect(floodDrift.sent).toBe(0);
  });

  it('comes up out of the water and goes down in it', () => {
    expect(sunkShare({ time: 0, sinking: 0 })).toBe(1);
    expect(sunkShare({ time: DRIFT_RISE, sinking: 0 })).toBe(0);
    expect(sunkShare({ time: 300, sinking: DRIFT_RISE / 2 })).toBe(0.5);
  });
});
