import { describe, expect, it, vi } from 'vitest';
import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { createStageArt } from '../../../dev/map-editor/src/art/stage-art.js';
import { MAPS } from '../../../dev/map-editor/src/maps.js';
import { FakeImage } from '../../support/fake-image.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';

function windowWithLateSprites() {
  const waiting = [];

  class LateImage extends FakeImage {
    addEventListener(type, listener) {
      (this.listeners ??= []).push(listener);
    }

    set src(value) {
      waiting.push(() => {
        super.src = value;
        this.listeners?.forEach((listener) => listener());
      });
    }
  }

  const window = {
    document: { createElement: () => new RecordingCanvas() },
    Image: LateImage,
    setTimeout: (callback) => callback(),
  };

  return { window, loadAll: () => waiting.splice(0).forEach((load) => load()) };
}

function editorContext() {
  const drawn = [];

  return { drawn, context: { drawImage: (...args) => drawn.push(args) } };
}

const SPAN = { left: VIEW_WIDTH * 0.5, right: VIEW_WIDTH * 2.5 };

describe("Steel & Dust's art in the map editor", () => {
  it('lays each screen of the road the view spans at its place on the road', () => {
    const art = createStageArt(windowWithLateSprites().window, { baseUrl: '' });
    const { drawn, context } = editorContext();

    art.draw(context, { map: MAPS[0].map, index: 0, span: SPAN });

    expect(drawn.map(([, x, y, width, height]) => [x, y, width, height])).toEqual(
      [0, 1, 2].map((screen) => [screen * VIEW_WIDTH, 0, VIEW_WIDTH, VIEW_HEIGHT]),
    );
    expect(drawn[0][0].width).toBe(VIEW_WIDTH * RENDER_SCALE);
    expect(drawn[0][0].recordingId()).not.toBe(drawn[1][0].recordingId());
  });

  it('keeps the screens it drew until the map changes', () => {
    const art = createStageArt(windowWithLateSprites().window, { baseUrl: '' });
    const first = editorContext();
    const again = editorContext();
    const edited = editorContext();
    const map = MAPS[0].map;

    art.draw(first.context, { map, index: 0, span: SPAN });
    art.draw(again.context, { map, index: 0, span: SPAN });
    art.draw(edited.context, { map: { ...map }, index: 0, span: SPAN });

    expect(again.drawn[0][0]).toBe(first.drawn[0][0]);
    expect(edited.drawn[0][0]).not.toBe(first.drawn[0][0]);
  });

  it('asks the editor to draw again as sprites load, with fresh screens', () => {
    const { window, loadAll } = windowWithLateSprites();
    const art = createStageArt(window, { baseUrl: '' });
    const redraw = vi.fn();
    const first = editorContext();
    const after = editorContext();
    art.watch(redraw);

    art.draw(first.context, { map: MAPS[0].map, index: 0, span: SPAN });
    expect(redraw).not.toHaveBeenCalled();

    loadAll();
    art.draw(after.context, { map: MAPS[0].map, index: 0, span: SPAN });

    expect(redraw).toHaveBeenCalled();
    expect(after.drawn[0][0]).not.toBe(first.drawn[0][0]);
  });
});
