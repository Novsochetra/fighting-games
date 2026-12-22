import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createView } from '../../../src/render/create-view.js';
import { renderFrame } from '../../../src/render/render-frame.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { FakeImage } from '../../support/fake-image.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'tonleSap');
const lake = mission.terrain.water.find((span) => span.lake);
const pool = mission.zones.find((zone) => zone.boss);

function createCanvas(width, height) {
  return Object.assign(new RecordingCanvas(), { width, height });
}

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
  Object.assign(game.player, { x: cameraX + 160 });
  game.camera.x = cameraX;
  screen.recording.log.length = 0;
  renderFrame(game, view);

  return screen.recording.log;
}

const firstDraw = (log, file) => log.findIndex((call) => call.startsWith(`drawImage(img(${file})`));

describe('the Tonle Sap landings in the running game', () => {
  it('draw the market pier at the near bank over the road and under the fighters and the boats', () => {
    const log = renderAt(lake.from - 250);
    const pier = firstDraw(log, 'pier-market.png');

    expect(pier).toBeGreaterThan(firstDraw(log, 'ground.png'));
    expect(pier).toBeLessThan(firstDraw(log, 'longboat.png'));
    expect(pier).toBeLessThan(firstDraw(log, 'hero_idle.png'));
  });

  it('draw the forest pier where the lake ends', () => {
    expect(firstDraw(renderAt(lake.to - 120), 'pier-forest.png')).toBeGreaterThan(-1);
  });

  it("lay the boss raft as the floor of Croc's Pool, lanterns lit", () => {
    const log = renderAt(pool.left);
    const raft = log.findIndex((call) => call.startsWith('drawImage(img(pool-raft.png)'));

    expect(raft).toBeGreaterThan(firstDraw(log, 'ground.png'));
    expect(log.slice(raft).some((call) => call.startsWith('drawImage(img(glow-halo.png)'))).toBe(
      true,
    );
  });
});
