import { describe, expect, it } from 'vitest';
import { isPadMode, startPadMode } from '../../../src/pad/pad-mode.js';
import { createTestGame } from '../../support/test-game.js';

class QuietSocket extends EventTarget {
  static OPEN = 1;
  static urls = [];

  constructor(url) {
    super();
    QuietSocket.urls.push(url);
  }

  send() {}

  close() {}
}

const windowAt = (href) => ({ location: new URL(href), WebSocket: QuietSocket });

describe('pad mode', () => {
  it('is off for the game opened as itself', () => {
    const game = createTestGame();

    expect(
      startPadMode({ window: windowAt('https://a.test/games/steel-and-dust-2/'), game }),
    ).toBeNull();
    expect(isPadMode(game)).toBe(false);
  });

  it('joins the room a QR code names, shows the touch controls and runs no fight', () => {
    const game = createTestGame();
    const padMode = startPadMode({
      window: windowAt('https://www.khmerarcade.games/games/steel-and-dust-2/?code=ABCDEF'),
      game,
    });
    const heard = [];
    padMode.listen((state) => heard.push(state.status));
    const url = new URL(QuietSocket.urls.at(-1));

    expect(isPadMode(game)).toBe(true);
    expect(game.device.touchUsed).toBe(true);
    expect(url.searchParams.get('role')).toBe('phone');
    expect(url.searchParams.get('code')).toBe('ABCDEF');
    expect(heard).toEqual(['joining']);
  });
});
