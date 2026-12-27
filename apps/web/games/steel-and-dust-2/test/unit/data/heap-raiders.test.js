import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { HEAP_MOVES } from '../../../src/data/enemies/moves/heap-moves.js';
import { HEAP_RAIDERS } from '../../../src/data/enemies/types/heap-raiders.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';
import { moveFrameAt } from '../../../src/sim/move-frames.js';

const { vaulter, beamsman } = HEAP_RAIDERS;
const HALF_A_SECOND = 30;
const MOVES_OF = [
  [vaulter, ['poleJab', 'vaultIn', 'poleHop']],
  [beamsman, ['beamSwing', 'ram', 'beatSpan']],
];

describe("Beng Mealea's raiders", () => {
  it('wear the sheets of men the older roads have', () => {
    expect(vaulter.sprite).toBe(ENEMY_TYPES.poler.sprite);
    expect(beamsman.sprite).toBe(ENEMY_TYPES.shorer.sprite);
  });

  it('are a frail one with reach, and a sturdy one a blow still stops at his work', () => {
    expect(vaulter.hp).toBeLessThanOrEqual(ENEMY_TYPES.assassin.hp);
    expect(vaulter.range).toBeGreaterThan(ENEMY_TYPES.assassin.range);
    expect(beamsman.hp).toBeGreaterThan(vaulter.hp);
    expect(beamsman.armor).toBe(false);
  });

  it('give half a second or more to answer the blow from the air', () => {
    for (const move of Object.values(HEAP_MOVES).filter(({ hitbox }) => hitbox)) {
      expect(move.startup - move.leapAt, move.name).toBeGreaterThanOrEqual(HALF_A_SECOND);
    }
  });

  it('time their strips frame for frame, inside the move', () => {
    for (const [{ sprite }, ids] of MOVES_OF) {
      for (const move of ids.map((id) => HEAP_MOVES[id]).filter(Boolean)) {
        const { frameAt, loopFrames, name, strip } = move;
        const { frames } = ENEMY_SPRITES[sprite].strips[strip];
        expect(frameAt, name).toHaveLength(frames);
        expect(frameAt[0]).toBe(0);
        expect([...frameAt].sort((first, second) => first - second)).toEqual(frameAt);
        expect(frameAt.at(-1)).toBeLessThan(moveLength(move));
        expect(loopFrames?.[1] ?? 0).toBeLessThan(frames);
      }
    }
  });

  it('strike with nothing while they vault away or beat a span', () => {
    for (const id of ['poleHop', 'beatSpan']) {
      expect(HEAP_MOVES[id]).toMatchObject({ hitbox: null, damage: 0, calm: true });
    }
  });

  it('have the timber down on the boards as it is heard to land', () => {
    const { startup, active, stroke, landsAt, loopFrames } = HEAP_MOVES.beatSpan;
    const [first, last, ticks] = loopFrames;
    expect(stroke).toBe((last - first + 1) * ticks);
    expect(active % stroke).toBe(0);

    const { hitFrame } = ENEMY_SPRITES[beamsman.sprite].strips.attack;
    const working = fighter(beamsman, { state: 'attack', move: HEAP_MOVES.beatSpan });
    expect(moveFrameAt(working, startup + landsAt)).toEqual(['attack', hitFrame ?? 4]);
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

describe('the sheets of the two', () => {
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

  it('show the Vaulter with his pole as he hops, or on his walk on a sheet without that', () => {
    const { strips } = ENEMY_SPRITES[vaulter.sprite];
    const up = fighter(vaulter, { state: 'air', vy: -2 });
    expect(enemyAnimation(up, { strips })).toEqual(['hop', 0]);
    expect(enemyAnimation(up, { strips: { ...strips, hop: undefined } })).toEqual(['walk', 1]);
  });
});
