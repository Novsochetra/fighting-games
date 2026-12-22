import { describe, expect, it } from 'vitest';
import { finishSteps } from '../../../../src/lib/steps.js';
import { drawLampGlows, glowSteps, shadeSteps } from '../../../../src/render/tiles/stone-light.js';

const SHADE = { color: '#000000', kits: { stone: '#2a4c58', lamp: '#ff9c58' } };

// a canvas of plain grey stone that keeps what is put and drawn on it
function stoneCanvas(width, height) {
  const canvas = { width, height, put: [], drawn: [] };
  const context = {
    canvas,
    globalAlpha: 1,

    drawImage: (...args) => canvas.drawn.push([context.globalAlpha, ...args]),

    getImageData: (x, y, wide, tall) => ({
      width: wide,
      height: tall,
      data: new Uint8ClampedArray(wide * tall * 4).fill(120),
    }),

    putImageData: (pixels) => canvas.put.push(pixels),
  };
  canvas.getContext = () => context;

  return canvas;
}

const shade = { kind: 'shade', color: 'stone', from: 40, to: 90, top: 150, bottom: 200 };
const lamp = { kind: 'lamp', color: 'lamp', x: 500, y: 180, reach: 40, floor: 200, strength: 0.8 };
const wash = { kind: 'wash', color: 'shade', from: 0, to: 700, top: 0, bottom: 216 };

function laying(lights) {
  const made = [];
  const createCanvas = (width, height) => {
    made.push(stoneCanvas(width, height));

    return made.at(-1);
  };
  const stretch = { from: 60, to: 520, zone: { lights } };

  return { made, laid: { stretch, createCanvas, shade: SHADE, height: 216 } };
}

const layShades = (canvas, laid) => finishSteps(shadeSteps(canvas.getContext(), laid));

describe('light and shade on the laid stone', () => {
  it('lays a shade back where it was taken from, cut to its stretch', () => {
    const { made, laid } = laying([wash, { ...shade, alphas: [0.4] }]);
    const canvas = stoneCanvas(460, 216);

    layShades(canvas, laid);

    expect(made).toHaveLength(1);
    expect([made[0].width, made[0].height]).toEqual([30, 50]);
    expect(canvas.drawn).toEqual([[1, made[0], 60, 150]]);
  });

  it('lays the shades of the back walls alone before the ground, the others after it', () => {
    const { made, laid } = laying([
      { ...shade, alphas: [0.4], onWall: true },
      { ...shade, alphas: [0.4], bottom: 180 },
    ]);

    layShades(stoneCanvas(460, 216), { ...laid, walls: true });
    layShades(stoneCanvas(460, 216), laid);

    expect(made.map(({ height }) => height)).toEqual([50, 30]);
  });

  // the other missions' frames are recorded call for call
  it('touches nothing on the canvas in a stretch without lamps', () => {
    const touched = [];
    const context = new Proxy({}, { set: (_, name) => touched.push(name) });

    drawLampGlows(context, { glows: [], tick: 9, cameraX: 0 });

    expect(touched).toEqual([]);
  });

  it('keeps what each lamp lights as a picture of its own, breathing at its strength', () => {
    const { made, laid } = laying([wash, lamp, { ...lamp, x: 900 }]);
    const glows = finishSteps(glowSteps(stoneCanvas(460, 216).getContext(), laid));
    const strengths = [0, 9, 18, 27, 36].map((tick) => {
      const canvas = stoneCanvas(768, 432);
      drawLampGlows(canvas.getContext(), { glows, tick, cameraX: 300 });

      expect(canvas.getContext().globalAlpha).toBe(1);

      return canvas.drawn[0][0];
    });

    expect(glows).toHaveLength(1);
    expect(glows[0]).toMatchObject({ canvas: made[0], strength: 0.8 });
    expect(glows[0].left + made[0].width).toBe(520);
    expect(new Set(strengths).size).toBeGreaterThan(3);
    expect(Math.max(...strengths)).toBeLessThanOrEqual(0.8);
    expect(Math.min(...strengths)).toBeGreaterThan(0.6);
  });

  it('takes one shade or half a lamp a step, as reading the stone back holds a frame', () => {
    const { made, laid } = laying([{ ...shade, alphas: [0.4] }, { ...shade, alphas: [0.2] }, lamp]);
    const context = stoneCanvas(460, 216).getContext();
    const read = [shadeSteps(context, laid), glowSteps(context, laid)].flatMap((steps) => {
      const counts = [];
      while (!steps.next().done) {
        counts.push(made.length);
      }

      return counts;
    });

    expect(read).toEqual([1, 2, 3, 3]);
  });

  it('draws only the lamps near the screen, each on the beat it has among them all', () => {
    const lit = [0, 900, 1800].map((left) => ({
      canvas: { width: 80 },
      left,
      top: 100,
      strength: 0.8,
    }));
    const drawnAt = (cameraX) => {
      const canvas = stoneCanvas(768, 432);
      drawLampGlows(canvas.getContext(), { glows: lit, tick: 40, cameraX });

      return canvas.drawn;
    };

    expect(drawnAt(800)).toHaveLength(1);
    expect(drawnAt(800)[0]).toEqual(drawnAt(600)[0]);
    expect(drawnAt(800)[0][2]).toBe(900);
    expect(drawnAt(1500)[0][0]).not.toBe(drawnAt(800)[0][0]);
  });
});
