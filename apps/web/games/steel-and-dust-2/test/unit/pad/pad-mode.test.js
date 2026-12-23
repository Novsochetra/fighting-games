import { describe, expect, it } from 'vitest';
import { isPadMode, startPadMode } from '../../../src/pad/pad-mode.js';
import { createTestGame } from '../../support/test-game.js';

class QuietSocket extends EventTarget {
  static OPEN = 1;
  static urls = [];
  static last = null;

  readyState = 1;
  sent = [];

  constructor(url) {
    super();
    QuietSocket.urls.push(url);
    QuietSocket.last = this;
  }

  send(text) {
    this.sent.push(JSON.parse(text));
  }

  say(message) {
    this.dispatchEvent(Object.assign(new Event('message'), { data: JSON.stringify(message) }));
  }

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

  it('asks who the player is when the game has no seat for it, and again when the seat goes', () => {
    const game = createTestGame();
    const padMode = startPadMode({
      window: windowAt('https://www.khmerarcade.games/games/steel-and-dust/?code=ABCDEF'),
      game,
    });
    const socket = QuietSocket.last;
    expect(game.mode).toBe('pad');

    socket.say({ type: 'joined', slot: 1 });
    expect(game.mode).toBe('pad');
    socket.say({ type: 'seat', seat: 0 });
    expect(game.mode).toBe('padSeat');

    padMode.beSeat(2);
    expect(game.mode).toBe('pad');
    expect(socket.sent).toContainEqual({ type: 'seat', seat: 2 });

    socket.say({ type: 'seat', seat: 0 });
    expect(game.mode).toBe('padSeat');

    socket.dispatchEvent(Object.assign(new Event('close'), { reason: 'closed' }));
    expect(game.mode).toBe('pad');
  });

  it('asks nothing of a phone the game seats as it joins', () => {
    const game = createTestGame();
    startPadMode({
      window: windowAt('https://www.khmerarcade.games/games/steel-and-dust/?code=ABCDEF'),
      game,
    });
    QuietSocket.last.say({ type: 'joined', slot: 1 });
    QuietSocket.last.say({ type: 'seat', seat: 2 });

    expect(game.mode).toBe('pad');
  });
});
