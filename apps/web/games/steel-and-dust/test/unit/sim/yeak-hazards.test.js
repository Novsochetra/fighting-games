import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { SPOUT_TICKS } from '../../../src/sim/hazards/spouts.js';
import { STEP_BLOCK, isCracking } from '../../../src/sim/hazards/step-blocks.js';
import { TIDE_RISE } from '../../../src/sim/hazards/tides.js';
import { floorBelow, groundAt } from '../../../src/sim/stage/terrain.js';
import { runTicks } from '../../support/test-game.js';
import { ROAD, playMove, yeakGame } from '../../support/yeak-game.js';

// a causeway that ends in deep water at x = 100
const CAUSEWAY = [
  [0, -60],
  [100, -60],
  [100, 0],
];
// and one that a tower's plinth climbs out of, by a tread at x = 120 and one at x = 104
const TO_THE_PLINTH = [
  [0, 16],
  [104, 16],
  [104, 8],
  [120, 8],
  [120, 0],
];
const wavesIn = (game) => game.projectiles.filter(({ kind }) => kind === 'tide');
const spoutsIn = (game) => game.projectiles.filter(({ kind }) => kind === 'spout');
const { clubSlam, floodWave, floodStamp, blockThrow } = ENEMY_MOVES;
const LANDS = clubSlam.clubLands.at[0] + 1;

describe("the Yeak's club on the stones", () => {
  it('sends a ring of water both ways from its head, not from his body', () => {
    const { game, boss } = yeakGame({ hero: 20 });
    playMove(game, boss, 'clubSlam', LANDS);
    const { shockwaves } = game;

    expect(shockwaves.map(({ direction }) => direction).sort()).toEqual([-1, 1]);
    expect(shockwaves.every(({ x }) => Math.abs(x - (boss.x - 96)) < 14)).toBe(true);
    expect(shockwaves.every(({ style }) => style === 'flood')).toBe(true);
    expect(wavesIn(game)).toEqual([]);
  });

  it('or a silty wave along the road ahead of him, that a stone breaks', () => {
    const stone = [
      [100, 0],
      [100, 16],
      [132, 16],
      [132, 0],
    ];
    const { game, boss } = yeakGame({ hero: 20, ground: stone });
    playMove(game, boss, 'floodWave', LANDS);
    const [wave] = wavesIn(game);

    expect(wave).toMatchObject({ direction: -1, look: 'flood', size: 2, y: ROAD });
    runTicks(game, 60);
    expect(wave.x).toBeGreaterThan(132);
    expect(wavesIn(game)).toEqual([]);
    expect(floodWave.lane).toBeGreaterThan(0);
  });

  it('starts it on his side of a stone that stops the club', () => {
    const stone = [
      [150, 0],
      [150, 16],
      [182, 16],
      [182, 0],
    ];
    const { game, boss } = yeakGame({ hero: 20, ground: stone });
    playMove(game, boss, 'floodWave', LANDS);
    const [wave] = wavesIn(game);

    expect(wave.x).toBeGreaterThan(182);
    expect(wave.y).toBe(ROAD);
  });

  it('breaks it where the causeway ends', () => {
    const { game, boss } = yeakGame({ at: 300, hero: 130, ground: CAUSEWAY });
    game.player.invincible = 9999;
    playMove(game, boss, 'floodWave', LANDS);
    const [wave] = wavesIn(game);
    runTicks(game, 80);

    expect(wave.x).toBeGreaterThan(90);
    expect(wave.y).toBe(ROAD);
    expect(wavesIn(game)).toEqual([]);
  });

  it('starts it on the paving where the club falls past the causeway end', () => {
    const { game, boss } = yeakGame({ at: 180, hero: 130, ground: CAUSEWAY });
    game.player.invincible = 9999;
    playMove(game, boss, 'floodWave', LANDS);

    expect(wavesIn(game)[0].x).toBeGreaterThanOrEqual(100);
    expect(wavesIn(game)[0].y).toBe(ROAD);
  });

  it('breaks both at the first tread up to a plinth, which stays dry', () => {
    for (const move of ['floodWave', 'clubSlam']) {
      const { game, boss } = yeakGame({ at: 260, hero: 90, ground: TO_THE_PLINTH });
      playMove(game, boss, move, LANDS);
      const [ahead] = [...wavesIn(game), ...game.shockwaves].filter((one) => one.direction < 0);
      const { hp } = game.player;
      runTicks(game, 80);

      expect(ahead.x, move).toBeGreaterThan(110);
      expect(ahead.y).toBe(ROAD);
      expect(game.player.hp).toBe(hp);
    }
  });

  it('lets one sent up against a tread swell before it breaks', () => {
    const { game, boss } = yeakGame({ at: 190, hero: 40, ground: TO_THE_PLINTH });
    playMove(game, boss, 'floodWave', LANDS);
    const [wave] = wavesIn(game);
    runTicks(game, 2);

    expect(wave.breakAt).toBe(TIDE_RISE);
  });

  it('sends three waves each way in his ultimate, one landing far from the next', () => {
    const { game, boss } = yeakGame({ at: 200, hero: 20 });
    game.player.invincible = 9999;
    const move = playMove(game, boss, 'churning', 1);
    const sent = [];
    for (let i = 0; i < 220; i++) {
      const before = new Set(wavesIn(game));
      runTicks(game, 1);
      sent.push(...wavesIn(game).filter((wave) => !before.has(wave)));
    }

    expect(sent.map(({ direction }) => direction).sort()).toEqual([-1, -1, -1, 1, 1, 1]);
    const [first, second, third] = move.clubLands.at;
    expect(Math.min(second - first, third - second)).toBeGreaterThan(38 + 20);
  });
});

describe('the spouts his stamp drives up', () => {
  it('boil round the spot the hero stood on, one after another, before any bursts', () => {
    const { game, boss } = yeakGame({ hero: 150 });
    playMove(game, boss, 'floodStamp', floodStamp.stamps.at + 1);
    const spouts = spoutsIn(game);

    expect(spouts.map(({ x }) => x)).toEqual([150, 96, 204]);
    expect(Math.max(...spouts.map(({ time }) => time))).toBeLessThanOrEqual(-40);
    expect(new Set(spouts.map(({ time }) => time)).size).toBe(3);
  });

  it('burst only through paving, never out of the open flood', () => {
    const { game, boss } = yeakGame({ at: 260, hero: 130, ground: CAUSEWAY });
    playMove(game, boss, 'floodStamp', floodStamp.stamps.at + 1);

    expect(spoutsIn(game).map(({ x }) => x)).toEqual([130, 184]);
  });

  it('boil on level paving, never half over the edge of a step', () => {
    const stepped = [
      [0, 0],
      [140, 0],
      [140, 16],
    ];
    const { game, boss } = yeakGame({ hero: 136, ground: stepped });
    playMove(game, boss, 'floodStamp', floodStamp.stamps.at + 1);

    for (const { x, y } of spoutsIn(game)) {
      expect([x - 14, x + 14].map((side) => groundAt(game.terrain, side))).toEqual([y, y]);
    }
  });

  it('strike who stays, spare who walks off, and are gone', () => {
    for (const [moves, hurt] of [
      [0, true],
      [26, false],
    ]) {
      const { game, boss } = yeakGame({ hero: 150 });
      playMove(game, boss, 'floodStamp', floodStamp.stamps.at + 1);
      const { hp } = game.player;
      game.player.x += moves;
      // he may stamp or strike again before the last of them is gone
      game.fighters = game.fighters.filter((fighter) => fighter !== boss);
      runTicks(game, floodStamp.stamps.delay + 60 + SPOUT_TICKS);
      expect(game.player.hp < hp, `${moves} px off`).toBe(hurt);
      expect(spoutsIn(game)).toEqual([]);
    }
  });
});

describe('the block he throws', () => {
  const thrown = (options) => {
    const { game, boss } = yeakGame({ hero: 130, ...options });
    playMove(game, boss, 'blockThrow', blockThrow.startup + 1);

    return { game, boss, block: game.stepBlocks[0] };
  };

  it('comes down where the hero stood, well after its shadow gathers there', () => {
    const { game, block } = thrown();
    const { hp } = game.player;

    expect(block).toMatchObject({ state: 'flies', to: { x: 130, y: ROAD } });
    runTicks(game, 30);
    expect(game.player.hp).toBe(hp);
    runTicks(game, STEP_BLOCK.flight);
    expect(game.player.hp).toBeLessThan(hp);
    expect(block.state).toBe('stands');
  });

  it('stands a while as a step, cracks and goes, and the road is as it was', () => {
    const { game, block } = thrown();
    game.player.x = 40;
    const { platforms } = MISSIONS[game.missionIndex].terrain;
    const shared = platforms.length;
    runTicks(game, STEP_BLOCK.flight + 1);

    expect(floorBelow(game.terrain, 130, 0)).toBe(ROAD - STEP_BLOCK.size);
    game.boss.ai.cooldown = 99999;
    runTicks(game, STEP_BLOCK.stands - 10);
    expect(isCracking(block)).toBe(true);
    runTicks(game, 20);
    expect(game.stepBlocks).toEqual([]);
    expect(floorBelow(game.terrain, 130, 0)).toBe(ROAD);
    expect(platforms).toHaveLength(shared);
  });

  it('lands on a deck the hero stands on', () => {
    const { game, boss } = yeakGame({ hero: 60, ground: CAUSEWAY });
    game.terrain.platforms.push({ x: 20, y: ROAD, width: 80, kind: 'tile' });
    playMove(game, boss, 'blockThrow', blockThrow.startup + 1);

    expect(game.stepBlocks[0].to).toEqual({ x: 60, y: ROAD });
  });

  it('is never one of more than two on the causeway', () => {
    const { game, boss } = thrown();
    for (const hero of [60, 200]) {
      game.player.x = hero;
      Object.assign(game.player, { invincible: 9999 });
      playMove(game, boss, 'blockThrow', blockThrow.startup + STEP_BLOCK.flight + 4);
    }

    expect(game.stepBlocks.filter(({ state }) => state === 'stands')).toHaveLength(2);
  });
});
