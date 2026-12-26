import { describe, expect, it } from 'vitest';
import { placeWords } from '../../../../src/sim/gallop/words.js';

const word = (text, x = 100, y = 100) => ({ text, x, y, time: 0, big: true });

describe('the words of a fight on the raft', () => {
  it('stand over one another, never on one another', () => {
    const game = { floaters: [word('Overboard!'), word('+300'), word('Sunk!')] };
    placeWords(game);

    expect(game.floaters.map(({ y }) => y)).toEqual([100, 90, 80]);
  });

  it('are one of a kind at a time, the newest', () => {
    const game = { floaters: [word('Overboard!', 60)] };
    placeWords(game);
    const second = word('Overboard!', 140);
    game.floaters.push(second);
    placeWords(game);

    expect(game.floaters).toEqual([second]);
  });

  it('leave the numbers of the blows where they rise', () => {
    const number = { text: '14', x: 100, y: 100, time: 0 };
    const game = { floaters: [word('Guard break!'), number] };
    placeWords(game);

    expect(number.y).toBe(100);
    expect(number.placed).toBeUndefined();
  });
});
