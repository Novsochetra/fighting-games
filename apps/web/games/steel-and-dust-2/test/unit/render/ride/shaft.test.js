import { describe, expect, it } from 'vitest';
import { drawShaft, layerTopOf } from '../../../../src/render/ride/shaft.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const image = { width: 384, height: 216 };
const layer = (extra = {}) => ({ name: 'vista', picture: { ready: true, image }, ...extra });

// the alpha each copy of the layer is laid at, at this share of the ride
function laidAlphas(shaftLayer, progress) {
  const alphas = [];
  const context = {
    globalAlpha: 1,

    drawImage() {
      alphas.push(this.globalAlpha);
    },
  };
  const layout = { progress, scroll: 216, direction: 1, shaftHeight: 216, travel: 432 };
  drawShaft({ context }, { art: { shaft: { layers: [shaftLayer] } }, layout, plane: 'back' });

  return alphas;
}

describe('a shaft layer that fades over the ride', () => {
  it('comes in, holds, and goes out again by its `fade` shares', () => {
    const fading = layer({ fade: [0, 0.2, 0.8, 1] });

    expect(laidAlphas(fading, 0)).toEqual([]);
    expect(laidAlphas(fading, 0.1)[0]).toBeCloseTo(0.5);
    expect(laidAlphas(fading, 0.5)).toEqual([1]);
    expect(laidAlphas(fading, 0.9)[0]).toBeCloseTo(0.5);
    expect(laidAlphas(fading, 1)).toEqual([]);
  });

  it('shows whole all the way without one', () => {
    expect(laidAlphas(layer(), 0)).toEqual([1]);
    expect(laidAlphas(layer(), 1)).toEqual([1]);
  });
});

describe('a shaft that ends at the zone ahead', () => {
  it("clips its layers to below that zone's walk line", () => {
    const calls = [];
    const context = {
      save: () => calls.push('save'),
      restore: () => calls.push('restore'),
      beginPath: () => {},
      rect: (...args) => calls.push(`rect(${args.join(',')})`),
      clip: () => calls.push('clip'),
      drawImage: () => calls.push('draw'),
    };
    const layout = { progress: 0.5, scroll: 216, direction: 1, shaftHeight: 216, travel: 432 };
    const art = { shaft: { layers: [layer()] } };
    drawShaft({ context }, { art, layout, plane: 'back', below: 40 });

    expect(calls).toEqual(['save', 'rect(0,40,384,176)', 'clip', 'draw', 'restore']);
  });
});

describe('a shaft layer that ends after its first `rows`', () => {
  it('lays only those rows of its picture', () => {
    const calls = [];
    const context = { globalAlpha: 1, drawImage: (...args) => calls.push(args.slice(1)) };
    const layout = { progress: 0.5, scroll: 216, direction: 1, shaftHeight: 216, travel: 432 };
    const art = { shaft: { layers: [layer({ rows: 100 })] } };

    drawShaft({ context }, { art, layout, plane: 'back' });

    expect(calls[0]).toEqual([0, 0, 384, 100, 0, 0, 384, 100]);
  });
});

// what a shaft of this one layer writes on the canvas
function drawnWith(shaftLayer, layout) {
  const { context, log } = createRecordingContext(null);
  const way = { scroll: 216, direction: 1, shaftHeight: 216, travel: 432, progress: 0.5 };
  drawShaft(
    { context },
    { art: { shaft: { layers: [shaftLayer] } }, layout: { ...way, ...layout }, plane: 'back' },
  );

  return log;
}

const named = (name) => ({ ready: true, image: { ...image, recordingId: () => name } });

describe('a shaft layer the heroes break through', () => {
  const cloud = {
    ...{ picture: named('thick'), frames: [named('thick'), named('thin')] },
    ...{ from: 0, x: 36, bursts: { at: 100, step: 60 } },
  };
  const falling = (scroll) => drawnWith(layer(cloud), { scroll, direction: -1, shaftHeight: 648 });

  it('is there only while it plays, at its own column', () => {
    expect([100, 130, 180, 240].map(falling)).toEqual([
      [],
      ['drawImage(thick,36,86)'],
      ['drawImage(thin,36,36)'],
      [],
    ]);
  });
});

describe('where a shaft layer stands on the screen', () => {
  it('is its first copy’s top, scrolled with the ride, both ways', () => {
    const art = { shaft: { layers: [layer({ name: 'grotto', from: 100 })] } };
    const up = { scroll: 400, direction: 1 };
    const down = { scroll: 400, direction: -1 };

    expect(layerTopOf(art, up, 'grotto')).toBe(400 - 100 - 216);
    expect(layerTopOf(art, down, 'grotto')).toBe(216 - 400 + 100);
    expect(layerTopOf(art, down, 'missing')).toBeNull();
  });
});

// the left edges and the planes a layer is laid at, the deck `aside` px from where it will land
function laidLefts(shaftLayer, { aside = 0, plane = 'back' } = {}) {
  const lefts = [];
  const context = { drawImage: (_image, x) => lefts.push(x) };
  const layout = { progress: 0.5, scroll: 216, direction: 1, shaftHeight: 216, travel: 432, aside };
  drawShaft({ context }, { art: { shaft: { layers: [shaftLayer] } }, layout, plane });

  return lefts;
}

describe('a shaft layer that keeps with the deck', () => {
  it('goes across the screen as the deck does, or a share of it', () => {
    expect(laidLefts(layer({ x: 10, drifts: 1 }), { aside: 100 })).toEqual([110]);
    expect(laidLefts(layer({ x: 10, drifts: 0.5 }), { aside: 100 })).toEqual([60]);
    expect(laidLefts(layer({ x: 10 }), { aside: 100 })).toEqual([10]);
  });
});

describe('a shaft layer that hides the line a zone ends on', () => {
  it('is laid on a plane of its own, over the zones and behind the riders', () => {
    const joining = layer({ join: true });

    expect(laidLefts(joining, { plane: 'join' })).toEqual([0]);
    expect(laidLefts(joining, { plane: 'back' })).toEqual([]);
    expect(laidLefts(joining, { plane: 'front' })).toEqual([]);
    expect(laidLefts(layer({ front: true }), { plane: 'front' })).toEqual([0]);
  });
});

describe('a shaft layer that is light', () => {
  // how each copy of the layer is laid on, and what the next thing drawn is laid on with
  function laidOn(shaftLayer) {
    const blends = [];
    const context = {
      globalCompositeOperation: 'source-over',

      drawImage() {
        blends.push(this.globalCompositeOperation);
      },
    };
    const layout = { progress: 0.5, scroll: 216, direction: 1, shaftHeight: 216, travel: 432 };
    drawShaft({ context }, { art: { shaft: { layers: [shaftLayer] } }, layout, plane: 'back' });

    return [...blends, context.globalCompositeOperation];
  }

  it('is laid on by its `blend`, and what comes after it is not', () => {
    expect(laidOn(layer({ blend: 'lighter' }))).toEqual(['lighter', 'source-over']);
    expect(laidOn(layer())).toEqual(['source-over', 'source-over']);
  });
});
