import { describe, expect, it, vi } from 'vitest';
import { createPadExits } from '../../../src/pad/pad-exits.js';

const locationAt = (href) => ({ href, assign: vi.fn(), replace: vi.fn(), reload: vi.fn() });

describe('where a pad goes', () => {
  it('leaves for the game itself, without the room’s code', () => {
    const location = locationAt('https://www.khmerarcade.games/games/steel-and-dust/?code=ABCDEF');
    createPadExits(location).leavePad();

    expect(location.replace).toHaveBeenCalledWith(
      'https://www.khmerarcade.games/games/steel-and-dust/',
    );
  });

  it('joins a room by a code typed in, on the same page', () => {
    const location = locationAt('https://www.khmerarcade.games/games/steel-and-dust/');
    createPadExits(location).joinPad('XYZ234');

    expect(location.assign).toHaveBeenCalledWith(
      'https://www.khmerarcade.games/games/steel-and-dust/?code=XYZ234',
    );
  });
});
