import { describe, expect, it } from 'vitest';
import { liveUrlFor } from '../../src/live-url.js';

const PRODUCTION = 'https://live.example';

describe('where the live service is', () => {
  it('is the production service for a page served over https', () => {
    const page = new URL('https://www.khmerarcade.games/games/x/');

    expect(liveUrlFor(page, PRODUCTION)).toBe(PRODUCTION);
  });

  it('is port 8766 of the computer that serves a dev page', () => {
    const page = new URL('http://192.168.1.20:8765/games/x/');

    expect(liveUrlFor(page, PRODUCTION)).toBe('http://192.168.1.20:8766');
  });
});
