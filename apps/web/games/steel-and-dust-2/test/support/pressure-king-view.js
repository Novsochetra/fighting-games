import { RENDER_SCALE } from '../../src/config.js';
import { createView } from '../../src/render/create-view.js';
import { drawFighter } from '../../src/render/fighters/draw-fighter.js';
import { drawGroundHazards, drawProjectiles } from '../../src/render/fx/hazards.js';
import { groundAt } from '../../src/sim/stage/terrain.js';
import { FakeImage } from './fake-image.js';
import { createGridContext } from './grid-canvas.js';
import { RecordingCanvas } from './recording-canvas.js';

// the painted water his flood is laid from
const POOL = {
  zoneScenes: {
    byName: {
      pool: {
        layers: ['ts-pool-water-back', 'ts-pool-water-back-turned'].map((name) => ({
          ...{ name, ready: true },
          image: new FakeImage(),
        })),
      },
    },
  },
};

// tells `onImage` of every picture that is drawn
const watching = (context, onImage) =>
  new Proxy(context, {
    get(target, name) {
      if (name !== 'drawImage') {
        return target[name];
      }

      return (image, ...box) => {
        onImage(image);
        target.drawImage(image, ...box);
      };
    },
  });

// draws him and what he throws on a canvas that tells what falls between its pixels, and which effect sheets were drawn
export function drawsPressureKing() {
  const grid = createGridContext();
  const images = new Set();
  const context = watching(grid.context, (image) => images.add(image));
  const view = createView({
    context,
    createCanvas: (width, height) => Object.assign(new RecordingCanvas(), { width, height }),
    createImage: () => new FakeImage(),
    baseUrl: '',
  });
  const { painter, fxSheets, enemySheets } = view;
  const drawn = () =>
    Object.keys(fxSheets.images).filter((name) => images.has(fxSheets.images[name]));

  function draw(game) {
    const { boss, tickCount, terrain } = game;
    const floorAt = (x) => groundAt(terrain, x);
    const cameraX = Math.round(game.camera.x);
    context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, -cameraX * RENDER_SCALE, 0);
    drawGroundHazards(painter, game.projectiles, fxSheets, { floorAt, cameraX });
    drawFighter(painter, { fighter: boss, enemySheets, fxSheets, tickCount, floorAt, cameraX });
    drawProjectiles(painter, game.projectiles, fxSheets, { backdrop: POOL });
  }

  return { draw, drawn, misses: grid.misses, counts: grid.counts };
}
