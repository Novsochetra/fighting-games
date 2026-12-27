import { describe, expect, it } from 'vitest';
import { GROUND_Y, VIEW_HEIGHT } from '../../../../src/config.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawMoats } from '../../../../src/render/scene/moats.js';
import { scenePalette } from '../../../../src/render/scene/scene-palette.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const SPAN = { from: 200, to: 240, level: GROUND_Y + 20 };
const { gully: colors } = scenePalette('phnomKulen');

function loaded(file) {
  const image = new FakeImage();
  image.src = `assets/backdrops/phnom-kulen/${file}`;

  return image;
}

const deep = { ready: true, image: loaded('deep.png'), from: 32 };
const ground = { ready: true, image: loaded('ground.png'), top: 4 };
const cliff = { ready: true, image: loaded('cliff.png'), mirrored: loaded('cliff.png') };

function drawn(gully) {
  const { context, log } = createRecordingContext(null);
  drawMoats(createPainter(context), {
    water: [SPAN],
    cameraX: 100,
    tick: 0,
    glints: ['#ffffff'],
    gully,
    summons: [],
  });

  return log;
}

// the rectangles filled over the breach, each with the colour it was filled in
function fills(log) {
  let color = null;

  return log.flatMap((call) => {
    if (call.startsWith('fillStyle=')) {
      color = call.slice('fillStyle='.length);
    }

    const rect = call.match(/^fillRect\((.+)\)$/);

    return rect ? [{ color, box: rect[1].split(',').map(Number) }] : [];
  });
}

const images = (log, file) => log.filter((call) => call.startsWith(`drawImage(img(${file})`));

describe('a breach in the road', () => {
  it("fills a dry gully with its road's earth, darker band by band down off the screen", () => {
    const log = drawn({ colors, deep: null, cliff: null });
    const [earth, ...shades] = fills(log);
    const alphas = log
      .filter((call) => call.startsWith('globalAlpha='))
      .map((call) => Number(call.split('=')[1]));

    expect(earth).toEqual({
      color: colors.earth,
      box: [SPAN.from, GROUND_Y, SPAN.to - SPAN.from, VIEW_HEIGHT - GROUND_Y],
    });
    expect(shades.every(({ color }) => color === colors.shade)).toBe(true);
    expect(Math.max(...shades.map(({ box }) => box[1] + box[3]))).toBeGreaterThanOrEqual(
      VIEW_HEIGHT,
    );
    expect(alphas.slice(0, -1)).toEqual(
      [...alphas.slice(0, -1)].sort((lower, higher) => lower - higher),
    );
  });

  it("lays the road's own body in the gully, from its cross-section's earth, under the shade", () => {
    const log = drawn({ colors, deep, cliff: null });
    const [earth] = images(log, 'deep.png');
    const shade = log.findIndex((call) => call === `fillStyle=${colors.shade}`);

    expect(earth.split(',')[2]).toBe(String(deep.from));
    expect(log.indexOf(earth)).toBeLessThan(shade);
  });

  it("stands each bank's rock face down the gully's sides, under the shade", () => {
    const log = drawn({ colors, deep, cliff });
    const walls = images(log, 'cliff.png');
    const shade = log.findIndex((call) => call === `fillStyle=${colors.shade}`);

    expect(walls).toHaveLength(2);
    expect(log.indexOf(walls[1])).toBeLessThan(shade);
    expect(walls.map((call) => Number(call.split(',')[5]))).toEqual([
      SPAN.from,
      SPAN.to - cliff.image.width,
    ]);
  });

  it("cuts the ravine from the road's own paving, its shade over it across the whole breach", () => {
    const picture = { ready: true, image: loaded('gully.png') };
    const log = drawn({ colors, ground, deep, cliff, picture });
    const paving = images(log, 'ground.png');
    const [ravine] = images(log, 'gully.png');
    const numbers = (call) =>
      call
        .split(',')
        .slice(1)
        .map((value) => Number.parseFloat(value));

    expect(paving.length).toBeGreaterThan(0);
    expect(paving.every((call) => numbers(call)[1] === ground.top)).toBe(true);
    expect(log.indexOf(paving.at(-1))).toBeLessThan(log.indexOf(ravine));
    expect(numbers(ravine)).toEqual([
      SPAN.from,
      GROUND_Y,
      SPAN.to - SPAN.from,
      picture.image.height,
    ]);
    expect(picture.image.height).toBeGreaterThanOrEqual(VIEW_HEIGHT - GROUND_Y);
    expect(images(log, 'deep.png')).toEqual([]);
  });

  it('leaves a moat to the water painted behind it, drawing no earth in it', () => {
    const log = drawn(null);

    expect(fills(log).map(({ color }) => color)).not.toContain(colors.earth);
    expect(images(log, 'deep.png')).toEqual([]);
  });

  // Bug: a white star flashed in the copper light of the Lily Moat.
  it('lays no light of its own on water that lies still', () => {
    const lightsOn = (more) => {
      const { context, log } = createRecordingContext(null);
      for (let tick = 0; tick < 600; tick += 20) {
        drawMoats(createPainter(context), {
          water: [{ ...SPAN, ...more }],
          ...{ cameraX: 100, tick, glints: ['#ffffff'], summons: [] },
        });
      }

      return fills(log).length;
    };

    expect(lightsOn({})).toBeGreaterThan(0);
    expect(lightsOn({ wash: 'still' })).toBe(0);
  });
});
