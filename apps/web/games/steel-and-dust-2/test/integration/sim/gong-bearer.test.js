import { afterEach, describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { blockHit } from '../../../src/sim/combat/block-hit.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { putOnBatRoad, standAt } from '../../support/bat-road.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const MISSION_COUNT = MISSIONS.length;
const BEAT = ENEMY_MOVES.gongBeat;

// a Gong Bearer `distance` off a hero who stands still, starting `moveId`
function facedWith(moveId, distance) {
  const game = createPlayingGame();
  const { player } = game;
  Object.assign(player, { x: 200, invincible: 0 });
  const raider = spawnRaiderAt(game, 'gongman', { x: 200 + distance, y: player.y });
  raider.ai.cooldown = 999;
  startMove(game, raider, moveId);

  return { game, player, raider };
}

// a beating on a road with bats over it, or on one with none, and a second raider beside him
function beating({ bats }) {
  const game = createPlayingGame();
  const { left } = bats ? putOnBatRoad(game, {}) : { left: 0 };
  const player = standAt(game, game.player, left + 120);
  const raider = standAt(game, spawnRaiderAt(game, 'gongman', player), left + 260);
  const other = standAt(game, spawnRaiderAt(game, 'grunt', player), left + 300);
  Object.assign(raider, { facing: -1 });
  Object.assign(game, { fighters: [player, raider, other], banner: null });
  Object.assign(game.stage, { waveIndex: 0, waveDelay: 0 });
  const sounds = [];
  game.io.sfx = (key) => sounds.push(key);
  startMove(game, raider, 'gongBeat');

  return { game, raider, other, sounds };
}

afterEach(() => {
  MISSIONS.length = MISSION_COUNT;
});

describe("the Gong Bearer's blows", () => {
  it.each([
    ['gongSwing', 28],
    ['gongShove', 20],
  ])('%s lands on a hero %d away', (moveId, distance) => {
    const { game, player } = facedWith(moveId, distance);
    const before = player.hp;
    runTicks(game, moveLength(ENEMY_MOVES[moveId]));

    expect(before - player.hp).toBe(ENEMY_MOVES[moveId].damage);
  });
});

describe('a blow stopped on the gong', () => {
  it('rings it with its own note and a ring of light', () => {
    const { game, raider, player } = facedWith('gongShove', 30);
    const sounds = [];
    game.io.sfx = (key) => sounds.push(key);
    blockHit(game, { attacker: player, target: raider, move: { damage: 7 } });

    expect(sounds).toEqual(['gongRing']);
    expect(game.effects.some(({ kind }) => kind === 'soundRing')).toBe(true);
  });
});

describe('the three strokes on the gong', () => {
  const gongs = (sounds) => sounds.filter((key) => key.startsWith('gongBeat'));

  it('sound each louder, ring out, and call the bats where bats live', () => {
    const { game, other, sounds } = beating({ bats: true });
    runTicks(game, BEAT.strokes[2] + 1);

    expect(gongs(sounds)).toEqual(['gongBeat', 'gongBeatTwo', 'gongBeatThree']);
    expect(game.effects.some(({ kind }) => kind === 'soundRing')).toBe(true);
    expect(sounds).toContain('batsStir');
    expect(game.batStream.phase).toBe('warn');
    expect(other.hurriedUntil).toBeUndefined();
  });

  it('only call the raiders on where there is no roost', () => {
    const { game, raider, other, sounds } = beating({ bats: false });
    runTicks(game, BEAT.strokes[2] + 1);

    expect(sounds).not.toContain('batsStir');
    expect(other.hurriedUntil).toBeGreaterThan(other.animTime);
    expect(raider.hurriedUntil).toBeUndefined();
  });

  it('are remembered by the tick of the first call', () => {
    const { game, raider } = beating({ bats: false });
    expect(game.gongCalledAt).toBeNull();
    runTicks(game, BEAT.strokes[2] + 1);
    const { gongCalledAt } = game;
    startMove(game, raider, 'gongBeat');
    runTicks(game, moveLength(BEAT));

    expect(gongCalledAt).toBeGreaterThan(0);
    expect(game.gongCalledAt).toBe(gongCalledAt);
  });

  it('stop at a blow that staggers him before the third', () => {
    const { game, raider, sounds } = beating({ bats: true });
    runTicks(game, BEAT.strokes[1] + 2);
    Object.assign(raider, { state: 'hurt', move: null, stateTime: 0, stun: 20 });
    runTicks(game, moveLength(BEAT));

    expect(gongs(sounds)).toEqual(['gongBeat', 'gongBeatTwo']);
    expect(sounds).not.toContain('batsStir');
  });
});
