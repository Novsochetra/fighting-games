import { describe, expect, it } from 'vitest';
import { isPadPath, padLink, qrImageOf } from '../../../src/pads/pad-link.js';
import { readPadAsk } from '../../../src/pads/pad-sockets.js';

const GAMES = ['steel-and-dust'];
const ask = (query) => readPadAsk(new URLSearchParams(query), GAMES);

describe('pad links', () => {
  it('send the phone to the pad page on the game’s own site', () => {
    const link = padLink({
      origin: 'https://www.khmerarcade.games',
      padPath: '/games/steel-and-dust/pad/',
      code: 'ABCDEF',
    });

    expect(link).toBe('https://www.khmerarcade.games/games/steel-and-dust/pad/?code=ABCDEF');
  });

  it('take only a plain path on the same site as the pad page', () => {
    expect(isPadPath('/games/steel-and-dust/pad/')).toBe(true);
    expect(isPadPath('//evil.example/pad')).toBe(false);
    expect(isPadPath('/games/../../pad')).toBe(false);
    expect(isPadPath('https://evil.example/')).toBe(false);
    expect(isPadPath(null)).toBe(false);
  });

  it('draw the link as an SVG image', () => {
    const image = qrImageOf('https://www.khmerarcade.games/games/steel-and-dust/pad/?code=ABCDEF');
    const svg = Buffer.from(image.split(',')[1], 'base64').toString();

    expect(image.startsWith('data:image/svg+xml;base64,')).toBe(true);
    expect(svg).toMatch(/^<svg[^>]+viewBox/);
    expect(svg).not.toMatch(/<script/);
  });
});

describe('what a pad socket asks', () => {
  it('opens a room for a game in the list, naming its pad page', () => {
    expect(ask('role=host&game=steel-and-dust&pad=/games/steel-and-dust/pad/')).toEqual({
      role: 'host',
      game: 'steel-and-dust',
      pad: '/games/steel-and-dust/pad/',
    });
  });

  it('joins a room by a code as a friend types it', () => {
    expect(ask('role=phone&game=steel-and-dust&code=ab cd-ef')).toEqual({
      role: 'phone',
      game: 'steel-and-dust',
      code: 'ABCDEF',
    });
  });

  it('asks nothing of a game off the list, a bad code or an unknown role', () => {
    expect(ask('role=host&game=kit-luy&pad=/pad/')).toBeNull();
    expect(ask('role=host&game=steel-and-dust&pad=//x')).toBeNull();
    expect(ask('role=phone&game=steel-and-dust&code=0OIL11')).toBeNull();
    expect(ask('role=admin&game=steel-and-dust&code=ABCDEF')).toBeNull();
  });
});
