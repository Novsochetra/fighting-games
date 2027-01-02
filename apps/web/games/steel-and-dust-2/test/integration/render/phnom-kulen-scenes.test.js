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

const mission = MISSIONS.find((one) => one.theme === 'phnomKulen');
const { scenes } = PAINTED_BACKDROPS[mission.theme];
const TRAIL = mission.zones[0];

const createCanvas = (width, height) => Object.assign(new RecordingCanvas(), { width, height });

// the road drawn with the left edge of the screen at road x `cameraX`
function renderAt(cameraX) {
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

  game.camera.x = Math.max(0, Math.min(cameraX, mission.length - VIEW_WIDTH));
  screen.recording.log.length = 0;
  renderFrame(game, view);

  return screen.recording.log;
}

const drawsOf = (log, name) =>
  log
    .filter((call) => call.startsWith(`drawImage(img(${name}.png)`))
    .map((call) => Number(call.split(',')[1]));
const isDrawn = (log, name) => drawsOf(log, name).length > 0;
const widthOf = (name) =>
  pngSize(join(import.meta.dirname, `../../../assets/backdrops/phnom-kulen/${name}.png`)).width;

const viewsAlong = ({ left, right }) =>
  Array.from(
    { length: Math.ceil((right - left) / VIEW_WIDTH) + 2 },
    (_, i) => left + (i - 0.9) * VIEW_WIDTH,
  );

describe.each(mission.zones)('Phnom Kulen, $label', (zone) => {
  it('draws every layer of its scene somewhere along it', () => {
    const own = scenes[zone.scene];
    const logs = viewsAlong(zone).flatMap(renderAt);

    for (const { name } of [...own.layers, ...own.fronts]) {
      expect(isDrawn(logs, name), name).toBe(true);
    }
  });
});

describe('the Lychee Trail', () => {
  // the far side moves so little that its one picture has to reach over every screen of the zone
  it('never shows an end of its far side', () => {
    const { name } = scenes.trail.plate;
    for (let cameraX = TRAIL.left; cameraX <= TRAIL.right - VIEW_WIDTH; cameraX += 96) {
      const [x] = drawsOf(renderAt(cameraX), name);
      expect(x, `${cameraX}`).toBeLessThanOrEqual(0);
      expect(x + widthOf(name), `${cameraX}`).toBeGreaterThanOrEqual(VIEW_WIDTH);
    }
  });

  it("stands the hanging rock before the lychee tree and the far trees, over the camp's floor", () => {
    const log = renderAt(TRAIL.left - 130);
    const placeOf = (name) =>
      log.findIndex((call) => call.startsWith(`drawImage(img(pk2-trail-${name}.png)`));

    expect(placeOf('mist-lychee')).toBeGreaterThan(-1);
    expect(placeOf('lychee')).toBeGreaterThan(placeOf('mist-lychee'));
    expect(placeOf('camp')).toBeGreaterThan(placeOf('lychee'));
    expect(drawsOf(log, 'pk2-trail-camp')).toEqual([270 - (TRAIL.left - 130)]);
  });
});
