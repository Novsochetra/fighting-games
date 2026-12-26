import { afterEach, describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { PROW_RAIDERS } from '../../../src/data/enemies/types/prow-raiders.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { movesetOf } from '../../../src/sim/fighters/loadout.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const { prow: TYPE } = PROW_RAIDERS;

// a Prow Bearer `distance` ahead of a hero on the same road, who is not yet taking his own turn
function facingProw(distance) {
  const game = createPlayingGame();
  const { player } = game;
  Object.assign(player, { x: 200, facing: 1, invincible: 0 });
  const prow = spawnRaiderAt(game, 'prow', { x: 200 + distance, y: player.y });
  prow.ai.cooldown = 1000;

  return { game, player, prow };
}

function strikeProw({ game, player, prow }, moveId) {
  startMove(game, player, moveId);
  runTicks(game, 14);

  return prow.maxHp - prow.hp;
}

afterEach(() => {
  Math.random = originalRandom;
});

describe("the Prow Bearer's blows", () => {
  it.each([
    [TYPE.attackMove, TYPE.range + 4],
    [TYPE.lungeMove, 45],
    [TYPE.lungeMove, 60],
    [TYPE.lungeMove, TYPE.lungeRange[1] - 1],
  ])('land with %s on a hero %i off', (moveId, distance) => {
    const { game, player, prow } = facingProw(distance);
    const before = player.hp;
    startMove(game, prow, moveId);
    runTicks(game, moveLength(ENEMY_MOVES[moveId]));

    expect(before - player.hp).toBe(ENEMY_MOVES[moveId].damage);
  });

  it('shove the hero back with the charge behind the board', () => {
    const { game, player, prow } = facingProw(56);
    startMove(game, prow, 'prowRush');
    runTicks(game, moveLength(ENEMY_MOVES.prowRush));

    expect(player.x).toBeLessThan(180);
    expect(prow.x).toBeLessThan(256 - 30);
    expect(player.state).not.toBe('down');
  });
});

describe("the Prow Bearer's charge", () => {
  function gaps() {
    const { game, player, prow } = facingProw(70);
    startMove(game, prow, 'prowRush');
    const seen = [];
    for (let tick = 0; tick < moveLength(ENEMY_MOVES.prowRush); tick++) {
      runTicks(game, 1);
      seen.push({ gap: prow.x - player.x, x: prow.x, hit: prow.hitConfirmed });
    }

    return seen;
  }

  it('drives the hero along before the board and never runs in among him', () => {
    const landed = gaps().filter(({ hit }) => hit);

    expect(landed.length).toBeGreaterThan(30);
    expect(Math.min(...landed.slice(4).map(({ gap }) => gap))).toBeGreaterThanOrEqual(23);
  });

  it('ends soon after it lands, and skids him back off the hero', () => {
    const landed = gaps().filter(({ hit }) => hit);
    const furthest = Math.min(...landed.map(({ x }) => x));

    expect(landed[0].x - furthest).toBeLessThan(45);
    expect(landed.at(-1).x - furthest).toBeGreaterThanOrEqual(3);
  });
});

describe("the Prow Bearer's board", () => {
  it('stops a light blow from the front while he stands', () => {
    const fight = facingProw(22);

    expect(strikeProw(fight, 'L1')).toBe(0);
  });

  it('is set aside late in his swing, and the blow gets through', () => {
    const fight = facingProw(22);
    startMove(fight.game, fight.prow, 'prowSwing');
    runTicks(fight.game, 20);

    expect(strikeProw(fight, 'L1')).toBeGreaterThan(0);
  });

  // a board is no boss's counter guard, which would answer a blow struck as his own falls
  it.each([
    ['prowSwing', 'L1'],
    ['prowSwing', 'K1'],
    ['prowRush', 'K1'],
  ])('turns nothing back on the hero as %s falls: his %s lands', (own, blow) => {
    const fight = facingProw(22);
    const { game, player, prow } = fight;
    player.invincible = 60;
    startMove(game, prow, own);
    prow.moveTime = ENEMY_MOVES[own].startup - movesetOf(game, player)[blow].startup;
    const struck = strikeProw(fight, blow);

    expect(struck).toBeGreaterThan(0);
    expect(game.floaters.map(({ text }) => text)).not.toContain('parry!');
    expect(prow.move?.id).not.toBe('guardStrike');
  });

  it('is up while he charges behind it', () => {
    const fight = facingProw(44);
    startMove(fight.game, fight.prow, 'prowRush');
    runTicks(fight.game, ENEMY_MOVES.prowRush.startup - 4);
    fight.prow.x = 222;

    expect(strikeProw(fight, 'L1')).toBe(0);
  });

  it('ends at his head, and a blow from a hero in the air over it gets past', () => {
    const fight = facingProw(20);
    const { player } = fight;
    Object.assign(player, { y: player.y - 30, airborne: true, state: 'air', vy: -1 });

    expect(strikeProw(fight, 'AL')).toBeGreaterThan(0);
  });

  it('guards only his front: a blow from behind lands', () => {
    const fight = facingProw(22);
    fight.prow.facing = 1;

    expect(strikeProw(fight, 'L1')).toBeGreaterThan(0);
    expect(fight.prow.facing).toBe(1);
  });
});
