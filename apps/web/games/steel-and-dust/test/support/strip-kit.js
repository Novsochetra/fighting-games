import { stripLayer } from '../../src/render/tiles/auto-grid.js';
import { createRecordingContext } from './recording-canvas.js';

const picture = (name, width, height) => ({
  image: { recordingId: () => name },
  width,
  height,
});

export const stripTops = (name, width) => picture(name, width, 32);

// a strip kit's look with pictures that only know their names and sizes
export const stripLook = (name = 'kit', extra = {}) => ({
  atlas: { recordingId: () => name },
  fill: picture(`${name}-fill`, 32, 32),
  fringe: picture(`${name}-fringe`, 64, 24),
  shading: {
    depthShade: 1,
    depthMax: 0.3,
    backShade: 0.3,
    color: `${name}-shade`,
    backColor: `${name}-tone`,
  },
  ...extra,
});

export const gridOf = (terrain, extra = {}) =>
  stripLayer(terrain, { fromColumn: 2, toColumn: 20, height: 216, ...extra });

// what a drawing drew, in order: [picture, sx, sy, width, height, x, y] of each drawImage
export function drawnBy(draw) {
  const { context, log } = createRecordingContext(null);
  draw(context);

  const draws = log
    .map((call) => call.match(/^drawImage\(([\w-]+),(.*)\)$/))
    .filter(Boolean)
    .map(([, name, args]) => [name, ...args.split(',').map(Number).slice(0, 6)]);

  return { draws, log };
}
