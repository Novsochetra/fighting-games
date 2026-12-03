import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createView } from '../../../src/render/create-view.js';
import { renderFrame } from '../../../src/render/render-frame.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { FakeImage } from '../../support/fake-image.js';
import { pngSize } from '../../support/png-size.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'tonleSap');
const { scenes } = PAINTED_BACKDROPS[mission.theme];

function createCanvas(width, height) {
  return Object.assign(new RecordingCanvas(), { width, height });
}

// the road drawn with the camera parked over the middle of one zone
function renderZone(index, prepare = () => {}) {
  const screen = createCanvas(768, 432);
  const view = createView({
    context: screen.getContext('2d'),
    createCanvas,
    createImage: () => new FakeImage(),
    baseUrl: '',
  });
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  runTicks(game, 2);
  const zone = mission.zones[index];
  game.camera.x = Math.min((zone.left + zone.right) / 2, mission.length) - VIEW_WIDTH / 2;
  prepare(game);
  screen.recording.log.length = 0;
  renderFrame(game, view);

  return screen.recording.log;
}

const drawsOf = (log, name) =>
  log
    .filter((call) => call.startsWith(`drawImage(img(${name}.png)`))
    .map((call) => Number(call.split(',')[1]));
const drawn = (log, name) => drawsOf(log, name).length > 0;
const widthOf = (name) =>
  pngSize(join(import.meta.dirname, `../../../assets/backdrops/tonle-sap/${name}.png`)).width;

describe('the Tonle Sap, zone by zone', () => {
  mission.zones.forEach((zone, index) => {
    // a slow layer of the zone next door may show at the screen's edge, never across its middle
    it(`shows ${zone.label} its own scene, and no other zone's across the middle`, () => {
      const log = renderZone(index);
      const own = scenes[zone.scene];

      for (const layer of [...own.layers, ...own.fronts]) {
        expect(drawn(log, layer.name), layer.name).toBe(true);
      }

      for (const [name, scene] of Object.entries(scenes).filter(([key]) => key !== zone.scene)) {
        const near = scene.layers[0].name;
        for (const x of drawsOf(log, near)) {
          expect(x > VIEW_WIDTH / 2 || x + widthOf(near) < VIEW_WIDTH / 2, name).toBe(true);
        }
      }
    });
  });

  it('lays the lake and its boats on the boat chase, the swell over the hulls', () => {
    const log = renderZone(mission.zones.findIndex((zone) => zone.lake));
    const first = (name) => log.findIndex((call) => call.startsWith(`drawImage(img(${name})`));

    expect(first('lake.png')).toBeGreaterThan(-1);
    expect(first('longboat.png')).toBeGreaterThan(first('lake.png'));
    expect(first('lake-front.png')).toBeGreaterThan(first('longboat.png'));
  });

  it("trails each boat's wake under the hulls, so it never veils the boat behind it", () => {
    const lake = mission.zones.findIndex((zone) => zone.lake);
    const log = renderZone(lake, (game) => {
      game.boats.forEach((boat) => Object.assign(boat, { sailing: true }));
    });
    const first = (name) => log.findIndex((call) => call.startsWith(`drawImage(img(${name})`));

    expect(first('wake.png')).toBeGreaterThan(-1);
    expect(first('wake.png')).toBeLessThan(first('longboat.png'));
  });

  it('lights the lamps of a lit scene with a glow added onto the paint', () => {
    const log = renderZone(0);
    const lit = log.indexOf('globalCompositeOperation=lighter');

    expect(lit).toBeGreaterThan(-1);
    expect(log.slice(lit).some((call) => call.startsWith('drawImage(img(glow-halo.png)'))).toBe(
      true,
    );
  });
});
