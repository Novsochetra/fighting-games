import { describe, expect, it, vi } from 'vitest';
import { installMapStart } from '../../../src/boot/map-start.js';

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
