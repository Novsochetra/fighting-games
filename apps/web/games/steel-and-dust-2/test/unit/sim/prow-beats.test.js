import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { thinkEnemy } from '../../../src/sim/brains/enemy/think-enemy.js';
import { blockHit } from '../../../src/sim/combat/block-hit.js';
import { blocksHit } from '../../../src/sim/combat/guard.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';
import { updateState } from '../../../src/sim/fighters/state-update.js';
import { updateEffects } from '../../../src/sim/fx/update-effects.js';
import { spawnEnemy, spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../support/test-game.js';

function facingProw(distance = 30) {
  const game = createPlayingGame();
  const { player } = game;
  const prow = spawnRaiderAt(game, 'prow', { x: player.x + distance, y: player.y });
  prow.ai.cooldown = 1000;

  return { game, player, prow };
}

const drawn = (fighter) => enemyAnimation(fighter, ENEMY_SPRITES.prow);

describe("the Prow Bearer's guard", () => {
  it('stays up through the first twenty ticks of his swing, then opens', () => {
    const { player, prow } = facingProw();
    Object.assign(prow, { state: 'attack', move: ENEMY_MOVES.prowSwing });

    const stopped = [2, 19, 20, 33].map((moveTime) =>
      blocksHit(player, Object.assign(prow, { moveTime }), { damage: 7 }),
    );

    expect(stopped).toEqual([true, true, false, false]);
  });

  it('turns slowly toward a hero who gets behind him', () => {
    const { game, player, prow } = facingProw();
    player.x = prow.x + 40;
    const facings = [];
    for (let tick = 0; tick < 24; tick++) {
      thinkEnemy(game, prow);
      facings.push(prow.facing);
    }

    expect(facings.slice(0, 8)).toEqual(Array(8).fill(-1));
    expect(facings.at(-1)).toBe(1);
  });

  it('rocks the board back on him in three frames and shows one BLOCK at a time', () => {
    const { game, player, prow } = facingProw();
    const hit = { attacker: player, target: prow, move: { damage: 7 }, x: 0, y: prow.y - 8 };

    blockHit(game, hit);
    expect(drawn(prow)).toEqual(['block', 0]);
    prow.blockFlash = 6;
    expect(drawn(prow)).toEqual(['block', 1]);
    prow.blockFlash = 3;
    expect(drawn(prow)).toEqual(['block', 2]);
    blockHit(game, hit);
    blockHit(game, hit);

    expect(game.floaters.filter((floater) => floater.text === 'block')).toHaveLength(1);
  });
});

describe('the Prow Bearer coming into a fight', () => {
  it('walks in ahead of the hero, whichever side his wave was due from', () => {
    const game = createPlayingGame();

    spawnEnemy(game, 'prow', -1);

    const prow = game.fighters.at(-1);
    expect(prow.x).toBeGreaterThan(game.player.x);
    expect(prow.facing).toBe(-1);
  });
});

describe('the Prow Bearer knocked off his feet', () => {
  it('gets up in seven beats, heaving the board after him', () => {
    const { prow } = facingProw();
    prow.state = 'getup';
    const beats = Array.from({ length: prow.def.getupTicks }, (_, stateTime) =>
      drawn(Object.assign(prow, { stateTime })),
    );

    expect([...new Set(beats.map(([strip]) => strip))]).toEqual(['getup']);
    const held = [0, 1, 2, 3, 4, 5, 6].map(
      (frame) => beats.filter(([, shown]) => shown === frame).length,
    );
    expect(Math.min(...held)).toBeGreaterThanOrEqual(3);
  });

  it('has his guard up on the tick he plants the board, and not before', () => {
    const { game, player, prow } = facingProw();
    const sounds = [];
    game.io.sfx = (key) => sounds.push(key);
    Object.assign(prow, { state: 'getup', stateTime: 0 });
    for (let tick = 1; tick < prow.def.getupTicks; tick++) {
      updateState(game, prow);
      expect(blocksHit(player, prow, { damage: 7 })).toBe(false);
    }

    updateState(game, prow);

    expect(blocksHit(player, prow, { damage: 7 })).toBe(true);
    expect(drawn(prow)[0]).toBe('block');
    expect(sounds).toContain('boardKnock');
  });

  it('is flat on his back as he bounces, never half upright', () => {
    const { prow } = facingProw();
    Object.assign(prow, { state: 'ko', airborne: true, koBounced: true, vy: -1.8 });

    expect(drawn(prow)).toEqual(['dead', 5]);
  });
});

describe("the Prow Bearer's leap", () => {
  const inAir = (prow, vy, more = {}) =>
    drawn(Object.assign(prow, { state: 'air', airborne: true, vy, ...more }));

  it('pushes off, flies with his feet tucked up, and lands low before he goes on', () => {
    const { game, prow } = facingProw(200);
    expect([-5.6, -4, 3].map((vy) => inAir(prow, vy))).toEqual([
      ['hop', 0],
      ['hop', 1],
      ['hop', 1],
    ]);

    const from = prow.x;
    Object.assign(prow, { state: 'idle', airborne: false, landedAt: prow.animTime, vx: 0 });
    thinkEnemy(game, prow);
    expect(drawn(prow)).toEqual(['hop', 2]);
    expect(prow).toMatchObject({ state: 'idle', x: from });

    prow.animTime += prow.def.landsFor;
    thinkEnemy(game, prow);
    expect(drawn(prow)[0]).toBe('walk');
  });

  it('keeps a worn board as it is, which was never painted leaning', () => {
    const { prow } = facingProw();
    prow.boardHits = 4;

    expect(inAir(prow, -5.6)).toEqual(['worn-hop', 0]);
    expect(drawn(Object.assign(prow, { state: 'idle', airborne: false }))[0]).toBe('idle');
  });
});

describe('what flies off the Prow Bearer when he is knocked out', () => {
  function flown(piece) {
    const { game, prow } = facingProw();
    knockOut(game, prow, 1);
    const gear = game.effects.find((effect) => effect.piece === piece);
    const seen = [];
    while (game.effects.includes(gear)) {
      updateEffects(game);
      seen.push({ frame: gear.frame, y: gear.y - gear.floor, x: gear.x });
    }

    return { prow, seen };
  }

  it('is his board, turning an eighth at a time, never a quarter', () => {
    const { prow, seen } = flown('loose');
    const turns = seen.map(({ frame }) => frame).filter((frame, i, all) => frame !== all[i - 1]);

    expect(drawn(prow)[0]).toBe('dead');
    expect(turns.slice(0, 8)).toEqual([0, 1, 2, 3, 4, 5, 6, 7]);
    expect(turns.slice(-2)).toEqual([8, 9]);
  });

  it('strikes the ground once, springs off it and lies still on it', () => {
    const { seen } = flown('loose');
    const down = seen.findIndex(({ frame }) => frame === 8);
    const after = seen.slice(down);

    expect(Math.min(...after.map(({ y }) => y))).toBeLessThan(-2);
    expect(after.at(-1).y).toBe(0);
    expect(seen.length).toBeGreaterThanOrEqual(180);
  });

  it('is his paddle too, thrown well clear of him', () => {
    const { seen } = flown('oar');

    expect(new Set(seen.map(({ frame }) => frame)).size).toBe(9);
    expect(Math.abs(seen.at(-1).x - seen[0].x)).toBeGreaterThan(40);
  });
});
