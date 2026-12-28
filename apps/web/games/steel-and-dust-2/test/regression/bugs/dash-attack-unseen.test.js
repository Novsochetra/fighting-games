import { describe, expect, it } from 'vitest';
import { isBlinkedOut } from '../../../src/render/fighters/draw-fighter.js';

const TICKS = [...Array(16).keys()];
const hero = (move) => ({ side: 'player', state: 'attack', invincible: 10, move: { id: move } });
const isSeenThroughout = (fighter) => TICKS.every((tick) => !isBlinkedOut(fighter, tick));

// a dash leaves him a few ticks in which nothing can hit him, and he blinked out in them just as his
// running attack wound up
describe('a hero who strikes out of a dash', () => {
  it('is seen from the first tick of the blow', () => {
    expect(isSeenThroughout(hero('DA'))).toBe(true);
  });

  it('still blinks in any other blow while nothing can hit him', () => {
    expect(isSeenThroughout(hero('L1'))).toBe(false);
  });
});
