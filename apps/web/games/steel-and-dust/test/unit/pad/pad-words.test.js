import { describe, expect, it } from 'vitest';
import { closedWords, phoneStatusWords, phoneWords } from '../../../src/pad/pad-words.js';

describe('what the phone pad says', () => {
  it('names the player and the way the presses go', () => {
    expect(phoneStatusWords({ status: 'playing', slot: 2, way: 'direct' })).toBe(
      'Player 2 · on Wi-Fi, direct',
    );
    expect(phoneWords(1, 'relay')).toBe('Phone 1 · over the internet');
    expect(phoneStatusWords({ status: 'joining' })).toBe('Joining…');
  });

  it('turns each word the live service closes with into the game’s own', () => {
    expect(closedWords('no-room')).toMatch(/code/);
    expect(closedWords('full')).toMatch(/Four phones/);
    expect(closedWords('lost')).toMatch(/connection/);
  });
});
