import { describe, expect, it } from 'vitest';
import { drawEclipseLight } from '../../../../../src/render/scene/eclipse/draw-light.js';
import { createPainter } from '../../../../../src/render/painter.js';
import { FLOOR, litRoad, stonePicture } from '../../../../support/lit-road.js';
import { createPixelCanvas } from '../../../../support/pixel-canvas.js';

const GREY = 96;

function lit(scene) {
  const canvas = stonePicture(384, 216);
  drawEclipseLight(createPainter(canvas.getContext('2d'), createPixelCanvas), scene);

  return canvas;
}

const warmth = ([red, , blue]) => red - blue;
const sum = ([red, green, blue]) => red + green + blue;
const lamp = { kind: 'pool', x: 300, y: FLOOR - 24, size: 'middle' };

describe('the light of an eclipse over the picture', () => {
  it('shades the world but not the sun, so its last thread and its crown stay as bright as painted', () => {
    const canvas = lit(litRoad({ phase: 1, heroX: 700 }));

    expect(sum(canvas.pixel(118, 68))).toBeGreaterThan(GREY * 3 * 0.95);
    expect(sum(canvas.pixel(330, 30))).toBeLessThan(GREY * 3 * 0.8);
    expect(sum(canvas.pixel(330, 30))).toBeGreaterThan(GREY * 3 * 0.55);
  });

  it('is bronze low and blue high at totality', () => {
    const canvas = lit(litRoad({ phase: 1, heroX: 700 }));

    expect(warmth(canvas.pixel(340, 200))).toBeGreaterThan(10);
    expect(warmth(canvas.pixel(340, 10))).toBeLessThan(-5);
  });

  it('lays a warm pool on the stone under a lamp, and hardly any on the air beside it', () => {
    const [bare, lamped] = [[], [lamp]].map((lights) =>
      lit(litRoad({ phase: 0.8, lights, heroX: 700 })),
    );
    const gain = (x, y) => sum(lamped.pixel(x, y)) - sum(bare.pixel(x, y));

    expect(gain(300, FLOOR + 2)).toBeGreaterThan(60);
    expect(warmth(lamped.pixel(300, FLOOR + 2))).toBeGreaterThan(
      warmth(bare.pixel(300, FLOOR + 2)) + 30,
    );
    expect(gain(330, FLOOR - 24)).toBeLessThan(gain(300, FLOOR + 2) / 3);
    expect(gain(200, FLOOR + 2)).toBeCloseTo(0, 5);
  });

  it('lights whoever stands near a lamp', () => {
    const chest = [324, FLOOR - 18];
    const [far, near] = [700, 324].map((heroX) =>
      lit(litRoad({ phase: 0.8, lights: [lamp], heroX })),
    );

    expect(warmth(near.pixel(...chest))).toBeGreaterThan(warmth(far.pixel(...chest)) + 4);
  });

  it('keeps the light in few hard steps: a row across a pool holds few colours', () => {
    const canvas = lit(litRoad({ phase: 0.8, lights: [lamp], heroX: 700 }));
    const row = Array.from({ length: 84 }, (_, i) =>
      canvas.pixel(258 + i, FLOOR + 4).map(Math.round),
    );

    expect(new Set(row.map(String)).size).toBeLessThan(16);
  });
});
