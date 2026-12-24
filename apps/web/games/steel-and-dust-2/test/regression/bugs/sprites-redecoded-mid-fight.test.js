import { describe, expect, it, vi } from 'vitest';
import { createGameView } from '../../../src/boot/game-view.js';
import { renderFrame } from '../../../src/render/render-frame.js';
import { FakeImage } from '../../support/fake-image.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { createPlayingGame } from '../../support/test-game.js';

// Bug: in a busy fight, most of all with two heroes on the road, Chrome let go of sprites' decoded
// pixels and decoded them again on their next draw, holding a frame for 50 to 80 ms now and then.
// The game's view now draws each loaded sprite from a bitmap that stays decoded, on the page's
// canvas and on every canvas it makes for itself (tinted flashes, stamps)
class BrowserImage extends FakeImage {
  loadListeners = [];

  addEventListener(type, listener) {
    if (type === 'load') {
      this.loadListeners.push(listener);
    }
  }

  set src(value) {
    this.path = value;
    super.src = value;
    this.loadListeners.forEach((listener) => listener());
  }
}

// a browser's context takes a drawImage of its own, which the recording one would not keep
function browserCanvas() {
  const canvas = new RecordingCanvas();
  const recording = canvas.getContext();
  const context = Object.create(recording, {
    drawImage: { value: recording.drawImage, writable: true },
  });
  canvas.getContext = () => context;

  return canvas;
}

const browserWindow = {
  Image: BrowserImage,
  navigator: { userAgentData: {} },
  createImageBitmap: async (image) => ({ recordingId: () => `bitmap(${image.name})` }),
  document: { createElement: () => browserCanvas() },
};

const settle = () => new Promise((resolve) => setTimeout(resolve, 0));

describe('sprites redecoded in the middle of a fight', () => {
  it('draws every hero sprite from its kept bitmap, on the page and on the canvases it makes', async () => {
    const page = browserCanvas();
    const view = createGameView({ window: browserWindow, canvas: page });
    const game = createPlayingGame({ settings: { hero: 'moss' } });
    renderFrame(game, view);
    await settle();

    const { log } = page.recording;
    log.length = 0;
    renderFrame(game, view);
    const heroDraws = log.filter((call) => /drawImage\((img|bitmap)\(hero_/.test(call));
    expect(heroDraws.length).toBeGreaterThan(0);
    expect(heroDraws.every((call) => call.startsWith('drawImage(bitmap('))).toBe(true);

    const [strip] = Object.values(view.heroSheets.moss.images);
    const made = view.loaders.createCanvas(8, 8);
    made.getContext('2d').drawImage(strip, 0, 0);
    expect(made.recording.log.at(-1)).toMatch(/^drawImage\(bitmap\(/);
  });

  it("keeps no bitmap of a road's own pictures, thousands of them, only of the sprites", async () => {
    const createImageBitmap = vi.fn(browserWindow.createImageBitmap);
    const window = { ...browserWindow, createImageBitmap };
    const view = createGameView({ window, canvas: browserCanvas() });
    renderFrame(createPlayingGame({ settings: { hero: 'moss' } }), view);
    await settle();

    const kept = createImageBitmap.mock.calls.map(([image]) => image.path);
    expect(Object.keys(view.backdrops)).not.toEqual([]);
    expect(kept.some((path) => path.includes('sprites/'))).toBe(true);
    expect(kept.filter((path) => path.includes('backdrops/'))).toEqual([]);
  });
});
