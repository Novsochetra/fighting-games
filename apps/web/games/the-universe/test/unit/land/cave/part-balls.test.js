import { describe, expect, it } from 'vitest';
import { ballsAround, isInBall } from '../../../../src/land/cave/part-balls.js';

const balls = ballsAround({
  rooms: [{ at: [0, 0, 0], wide: 10, tall: 4 }],
  tubes: [{ from: [100, 0, 0], way: [40, 0, 0], wide: 3, wideEnd: 5 }],
});

describe('the balls round the open air of a cave', () => {
  it('hold every room and both ends of every tunnel', () => {
    [
      [9, 0, 0],
      [100, 3, 0],
      [140, 0, 5],
    ].forEach((at) => expect(isInBall(balls, at)).toBe(true));
  });

  it('leave out the land between them', () => {
    expect(isInBall(balls, [50, 0, 0])).toBe(false);
  });
});
