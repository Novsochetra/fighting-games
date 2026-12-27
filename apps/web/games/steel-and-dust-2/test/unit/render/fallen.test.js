import { describe, expect, it } from 'vitest';
import { isBlinkedOut } from '../../../src/render/fighters/draw-fighter.js';
import { fallenOnPlates } from '../../../src/render/fighters/fallen.js';

const seenIn = (hero) =>
  Array.from({ length: 16 }, (_, tick) => !isBlinkedOut({ side: 'player', ...hero }, tick));

describe('a hero who lies on the bed he fell on', () => {
  it('is in the picture every tick, though nothing strikes him', () => {
    const lying = { state: 'down', stateTime: 4, invincible: 50 };

    expect(seenIn({ ...lying, fallen: { onPlates: true } })).not.toContain(false);
    expect(seenIn(lying)).toContain(false);
  });

  it('lies before the plates of the bed, and is among the others once he leaps or in a pool', () => {
    const lying = { fallen: { onPlates: true } };
    const fighters = [
      lying,
      { fallen: { onPlates: true, leap: {} } },
      { fallen: { onPlates: false } },
      { fallen: null },
      {},
    ];

    expect(fallenOnPlates({ fighters })).toEqual([lying]);
  });
});
