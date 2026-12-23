import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { HEAP_MOVES } from '../../../src/data/enemies/moves/heap-moves.js';
import { HEAP_RAIDERS } from '../../../src/data/enemies/types/heap-raiders.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { enemyAnimation, moveFrameAt } from '../../../src/sim/enemy-animation.js';

const { vaulter, sawyer, thornman } = HEAP_RAIDERS;
// the strips their sheets have beyond any raider's (concepts/stages/beng-mealea/notes/raider-sheets.md)
const OWN_STRIPS = { vault: 14, hop: 2, saw: 8 };
const HALF_A_SECOND = 30;
const MOVES_OF = [
  [vaulter, ['farJab', 'vaultIn', 'poleHop']],
  [sawyer, ['sawHack', 'sawPost']],
  [thornman, ['thornShove']],
];

describe("Beng Mealea's raiders", () => {
  it('are a frail one with reach, a sturdy one with a wide slow blow, and a slow one behind a shield', () => {
    expect(vaulter.hp).toBeLessThanOrEqual(ENEMY_TYPES.assassin.hp);
    expect(vaulter.range).toBeGreaterThan(ENEMY_TYPES.assassin.range);
    expect(ENEMY_MOVES.sawHack.startup).toBeGreaterThan(ENEMY_MOVES.pipe.startup);
    expect(ENEMY_MOVES.sawHack.hitbox[2]).toBeGreaterThan(ENEMY_MOVES.pipe.hitbox[2]);
    expect(thornman.speed).toBeLessThan(ENEMY_TYPES.shield.speed);
    expect(ENEMY_MOVES.thornShove.damage).toBeLessThan(ENEMY_MOVES.bash.damage);
  });

  it('give half a second or more to answer every blow, and as long to the one from the air', () => {
    for (const move of Object.values(HEAP_MOVES).filter(({ hitbox }) => hitbox)) {
      expect(move.startup - (move.leapAt ?? 0), move.name).toBeGreaterThanOrEqual(HALF_A_SECOND);
    }
  });

  it('time their own strips frame for frame, inside the move', () => {
    for (const move of Object.values(HEAP_MOVES).filter(({ frameAt }) => frameAt)) {
      const { frameAt, loopFrames, name, strip } = move;
      expect(frameAt, name).toHaveLength(OWN_STRIPS[strip]);
      expect(frameAt[0]).toBe(0);
      expect([...frameAt].sort((first, second) => first - second)).toEqual(frameAt);
      expect(frameAt.at(-1)).toBeLessThan(moveLength(move));
      expect(loopFrames?.[1] ?? 0).toBeLessThan(OWN_STRIPS[strip]);
    }
  });

  it('strike with nothing while they vault away or saw', () => {
    for (const id of ['poleHop', 'sawPost']) {
      expect(HEAP_MOVES[id]).toMatchObject({ hitbox: null, damage: 0, calm: true });
    }
  });
});

const fighter = (def, fields) => ({
  def,
  animTime: 0,
  spriteName: null,
  spriteStart: 0,
  vy: 0,
  ...fields,
});

describe('the sheets of the three', () => {
  it('have every frame their moves play', () => {
    for (const [def, moves] of MOVES_OF) {
      const { strips } = ENEMY_SPRITES[def.sprite];
      for (const id of moves) {
        const move = ENEMY_MOVES[id];
        for (let time = 0; time < moveLength(move); time++) {
          const [strip, frame] = moveFrameAt(fighter(def, { state: 'attack', move }), time);
          expect(strips[strip].frames, `${id} at ${time}`).toBeGreaterThan(frame);
        }
      }
    }
  });

  it('have what is theirs alone', () => {
    const { vault, hop } = ENEMY_SPRITES[vaulter.sprite].strips;
    const { saw } = ENEMY_SPRITES[sawyer.sprite].strips;

    expect([vault.frames, hop.frames, saw.frames]).toEqual([14, 2, 8]);
    expect(ENEMY_SPRITES[thornman.sprite].strips.fall.frames).toBe(9);
  });

  it('show the Vaulter with his pole as he hops, or on his walk on a sheet without that', () => {
    const { strips } = ENEMY_SPRITES[vaulter.sprite];
    const up = fighter(vaulter, { state: 'air', vy: -2 });
    expect(enemyAnimation(up, { strips })).toEqual(['hop', 0]);
    expect(enemyAnimation(up, { strips: { ...strips, hop: undefined } })).toEqual(['walk', 1]);
  });

  it('show the Thorn Bearer thrown and getting up with his hurdle, but dying without it', () => {
    const { strips } = ENEMY_SPRITES[thornman.sprite];
    const stripOf = (state, sheet) =>
      enemyAnimation(fighter(thornman, { state, stateTime: 0, airborne: true }), sheet)[0];

    for (const state of ['juggle', 'down', 'getup']) {
      expect(stripOf(state, { strips })).toBe('fall');
      expect(stripOf(state, { strips: { ...strips, fall: undefined } })).toBe('ko');
    }

    expect(stripOf('ko', { strips })).toBe('ko');
  });

  it('spring once as they fall dead without coming back on to their feet', () => {
    for (const { sprite } of [vaulter, sawyer, thornman]) {
      const dead = fighter({}, { state: 'ko', airborne: true, vy: -1.8 });
      expect(enemyAnimation(dead, ENEMY_SPRITES[sprite])).toEqual(['ko', 1]);
      expect(enemyAnimation({ ...dead, koBounced: true }, ENEMY_SPRITES[sprite])).toEqual([
        'ko',
        2,
      ]);
    }
  });

  it('get up through crouches their sheets have', () => {
    for (const { sprite } of [vaulter, sawyer, thornman]) {
      const { rise, strips } = ENEMY_SPRITES[sprite];
      const [strip, ...crouches] = rise;
      const last = fighter({}, { state: 'getup', stateTime: 15 });
      expect(enemyAnimation(last, ENEMY_SPRITES[sprite])).toEqual([strip, crouches.at(-1)]);
      expect(strips[strip].frames).toBeGreaterThan(Math.max(...crouches));
    }
  });

  it('show every crouch of theirs on the way up, each as long', () => {
    for (const { sprite } of [vaulter, sawyer, thornman]) {
      const [strip, ...crouches] = ENEMY_SPRITES[sprite].rise;
      const ticks = Array.from({ length: 6 }, (_, tick) =>
        enemyAnimation(
          fighter({}, { state: 'getup', stateTime: 10 + tick }),
          ENEMY_SPRITES[sprite],
        ),
      );

      const share = 6 / crouches.length;
      expect(ticks).toEqual(ticks.map((_, tick) => [strip, crouches[Math.floor(tick / share)]]));
    }
  });
});
