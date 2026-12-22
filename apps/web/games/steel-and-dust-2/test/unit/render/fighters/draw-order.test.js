import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../../src/data/enemies/enemy-moves.js';
import { drawOrder } from '../../../../src/render/fighters/draw-order.js';

const hero = { side: 'player', state: 'idle' };
const partner = { side: 'player', state: 'run' };
const raider = { side: 'enemy', state: 'walk' };
const fallen = { side: 'enemy', state: 'ko' };
const lionAt = (moveTime, move = ENEMY_MOVES.lionStone) => ({
  side: 'enemy',
  state: 'attack',
  move,
  moveTime,
});

describe('who is drawn over whom', () => {
  it('is the fallen, then the raiders, then the heroes, each as they stand in the list', () => {
    expect(drawOrder([hero, partner, raider, fallen])).toEqual([fallen, raider, hero, partner]);
  });

  it('is a fallen hero over fallen raiders, and under everyone who still stands', () => {
    const down = { side: 'player', state: 'ko' };
    expect(drawOrder([down, raider, fallen, partner])).toEqual([fallen, down, raider, partner]);
  });

  // the statue sat over the lion that fought, and hid its blows
  it('is the living lion over the one that is stone, whichever comes first', () => {
    const statue = lionAt(300);
    expect(drawOrder([raider, statue, hero])).toEqual([statue, raider, hero]);
    expect(drawOrder([statue, raider, hero])).toEqual([statue, raider, hero]);
  });

  it('is as the list has it while a lion only turns to stone', () => {
    const turning = lionAt(2);
    expect(drawOrder([raider, turning])).toEqual([raider, turning]);
  });
});
