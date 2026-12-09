import { describe, expect, it, vi } from 'vitest';
import { installMapStart, mapStartAddress, readMapStart } from '../../../src/boot/map-start.js';

const PAGE = 'http://localhost:8765/games/steel-and-dust/index.html';
const game = { missionIndex: 2, player: { x: 1234.6 } };

// every channel of a name hears what another posts, as across a browser's tabs
function fakeChannels() {
  const listeners = [];

  return class {
    addEventListener(_, listener) {
      listeners.push(listener);
    }

    postMessage(data) {
      listeners.forEach((listener) => listener({ data }));
    }
  };
}

describe('the spot the map editor opens the game at', () => {
  it('reads a mission and a spot on its road', () => {
    expect(readMapStart('?map-start=3:1200')).toEqual({ mission: 3, x: 1200 });
    expect(readMapStart('?code=AB12&map-start=0:70')).toEqual({ mission: 0, x: 70 });
  });

  it('reads nothing from an ordinary address or a broken spot', () => {
    expect(readMapStart('')).toBeNull();
    expect(readMapStart('?map-start=one:two')).toBeNull();
    expect(readMapStart('?map-start=1.5:20')).toBeNull();
  });

  it('opens again where the hero stands now', () => {
    expect(mapStartAddress(`${PAGE}?map-start=2:100&code=X`, game)).toBe(
      `${PAGE}?map-start=2%3A1235&code=X`,
    );
  });

  it("loads the page again there when the editor saves one of the game's maps", () => {
    const BroadcastChannel = fakeChannels();
    const replace = vi.fn();
    const window = {
      BroadcastChannel,
      location: { search: '?map-start=2:100', href: `${PAGE}?map-start=2:100`, replace },
    };

    expect(installMapStart(window, game)).toEqual({ mission: 2, x: 100 });

    const editor = new BroadcastChannel();
    editor.postMessage({ type: 'map-saved', game: 'kit-luy', file: 'a.js' });
    expect(replace).not.toHaveBeenCalled();

    editor.postMessage({ type: 'map-saved', game: 'steel-and-dust', file: '03-bamboo-pass.js' });
    expect(replace).toHaveBeenCalledWith(`${PAGE}?map-start=2%3A1235`);
  });

  it('listens for nothing on an ordinary visit', () => {
    const window = { BroadcastChannel: vi.fn(), location: { search: '', href: PAGE } };

    expect(installMapStart(window, game)).toBeNull();
    expect(window.BroadcastChannel).not.toHaveBeenCalled();
  });
});
