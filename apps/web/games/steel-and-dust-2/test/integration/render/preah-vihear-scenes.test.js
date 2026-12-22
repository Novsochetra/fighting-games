import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createView } from '../../../src/render/create-view.js';
import { renderFrame } from '../../../src/render/render-frame.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { FakeImage } from '../../support/fake-image.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'preahVihear');
const { scenes } = PAINTED_BACKDROPS[mission.theme];

function createCanvas(width, height) {
  return Object.assign(new RecordingCanvas(), { width, height });
}

function viewOn(screen) {
  return createView({
    context: screen.getContext('2d'),
    createCanvas,
    createImage: () => new FakeImage(),
    baseUrl: '',
  });
}

function playingGame() {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  runTicks(game, 2);

  return game;
}

// one frame of the game as it stands, as the calls the screen's canvas was given
function drawFrame(game) {
  const screen = createCanvas(768, 432);
  const view = viewOn(screen);
  renderFrame(game, view);

  screen.recording.log.length = 0;

  renderFrame(game, view);

  return screen.recording.log;
}

const drawn = (log, file) => log.some((call) => call.startsWith(`drawImage(img(${file})`));

describe('Preah Vihear, zone by zone', () => {
  mission.zones.forEach((zone, index) => {
    it(`shows ${zone.label} its own sky, layers and fronts`, () => {
      const game = playingGame();
      game.stage.zoneIndex = index;
      game.camera.x = Math.min(zone.left + 40, mission.length - VIEW_WIDTH);

      const log = drawFrame(game);
      const scene = scenes[zone.scene];

      for (const layer of [scene.plate, ...scene.layers, ...scene.fronts]) {
        expect(drawn(log, `${layer.name}.png`), `${zone.label} ${layer.name}`).toBe(true);
      }
    });
  });

  it('scrolls the cliff past the basket on the way up, under the plain far below', () => {
    const game = playingGame();
    const zone = mission.zones[0];
    Object.assign(game.stage, { zoneIndex: 0, waveIndex: zone.waves.length - 1, spawnQueue: [] });
    game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
    openExit(game, zone);
    game.camera.x = zone.exit.fromCameraX;
    stand(game, game.player, zone.exit.x + zone.exit.width / 2);
    runTicks(game, zone.exit.brace + zone.exit.ride / 4);

    const log = drawFrame(game);

    for (const file of ['basket.png', 'dock-wall.png', 'ride-vista.png']) {
      expect(drawn(log, file), file).toBe(true);
    }
  });
});
