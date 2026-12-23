import { describe, expect, it } from 'vitest';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { createView } from '../../../src/render/create-view.js';
import { renderFrame } from '../../../src/render/render-frame.js';
import { BENG_MEALEA, clearedZone } from '../../support/beng-mealea-route.js';
import { FakeImage } from '../../support/fake-image.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { stand } from '../../support/ride-game.js';

const { scenes } = PAINTED_BACKDROPS.bengMealea;
const createCanvas = (width, height) => Object.assign(new RecordingCanvas(), { width, height });

function recordedView(canvases) {
  const screen = createCanvas(768, 432);
  const view = createView({
    context: screen.getContext('2d'),

    createCanvas: (width, height) => {
      canvases.push(createCanvas(width, height));

      return canvases.at(-1);
    },

    createImage: () => new FakeImage(),
    baseUrl: '',
  });

  return { screen, view };
}

// one frame with the hero in the middle of the zone, and all that was laid into pictures for it
function frameOf(zone) {
  const canvases = [];
  const { game } = clearedZone(zone.scene);
  stand(game, game.player, (zone.left + zone.right) / 2);
  game.camera.x = game.player.x - 192;

  const { screen, view } = recordedView(canvases);
  renderFrame(game, view);

  return { frame: screen.recording.log, laid: canvases.flatMap((canvas) => canvas.recording.log) };
}

const drawn = (log, file) => log.some((call) => call.includes(`img(${file})`));

describe('Beng Mealea, zone by zone', () => {
  it.each(BENG_MEALEA.zones.map((zone) => [zone.label, zone]))(
    'draws %s on its own plate, from its own kit',
    (_, zone) => {
      const { frame, laid } = frameOf(zone);

      expect(drawn(frame, `${scenes[zone.scene].plate.name}.png`)).toBe(true);
      expect(drawn([...frame, ...laid], `fill-${zone.tiles.kit}.png`)).toBe(true);
    },
  );
});
