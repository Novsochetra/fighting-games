import { expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createView } from '../../../src/render/create-view.js';
import { renderFrame } from '../../../src/render/render-frame.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { FakeImage } from '../../support/fake-image.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { createTestGame } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomKulen');
const walls = mission.zones.slice(0, -1).map(({ label, right }) => [label, right]);

const canvasOf = (width, height) => Object.assign(new RecordingCanvas(), { width, height });

function callsAt(right) {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  Object.assign(game.camera, { x: right - VIEW_WIDTH });
  const screen = canvasOf(768, 432);
  const view = createView({
    context: screen.getContext('2d'),
    createCanvas: canvasOf,
    createImage: () => new FakeImage(),
    baseUrl: '',
  });
  renderFrame(game, view);

  return screen.recording.log;
}

// with the screen at a zone's wall the next zone's tiles begin just past its edge: the old road was taken to
// show there, and hundreds of its stones were drawn under the tiles and clipped away, all through the last fight
it.each(walls)('draws no old road under the tiles at the end of %s', (_, right) => {
  expect(callsAt(right)).not.toContain('clip(evenodd)');
});
