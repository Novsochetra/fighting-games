import { describe, expect, it } from 'vitest';
import { closedWords, phoneStatusWords, phoneWords } from '../../../src/pad/pad-words.js';

describe('what the phone pad says', () => {
  it('names the player and the way the presses go', () => {
    expect(phoneStatusWords({ status: 'playing', slot: 1, seat: 2, way: 'direct' })).toBe(
      'Player 2 · on Wi-Fi, direct',
    );
    expect(phoneStatusWords({ status: 'playing', slot: 1, seat: 0, way: 'relay' })).toBe(
      'Phone 1 · over the internet',
    );
    expect(phoneWords(1, 'relay')).toBe('Phone 1 · over the internet');
    expect(phoneStatusWords({ status: 'joining' })).toBe('Joining…');
  });

  it('adds how late a phone’s presses come on Wi-Fi, once the game has timed it', () => {
    expect(phoneWords(1, 'direct', { usual: 4, worst: 31 })).toBe(
      'Phone 1 · on Wi-Fi, direct · 4 ms, up to 31 ms',
    );
    expect(phoneWords(1, 'direct', null)).toBe('Phone 1 · on Wi-Fi, direct');
  });

  it('turns each word the live service closes with into the game’s own', () => {
    expect(closedWords('no-room')).toMatch(/code/);
    expect(closedWords('full')).toMatch(/Four phones/);
    expect(closedWords('lost')).toMatch(/connection/);
  });
});
