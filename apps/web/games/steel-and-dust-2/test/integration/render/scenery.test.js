import { describe, expect, it } from 'vitest';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createView } from '../../../src/render/create-view.js';
import { renderFrame } from '../../../src/render/render-frame.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { FakeImage } from '../../support/fake-image.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

function createCanvas(width, height) {
  return Object.assign(new RecordingCanvas(), { width, height });
}

function recordedView() {
  const screen = createCanvas(768, 432);
  const view = createView({
    context: screen.getContext('2d'),
    createCanvas,
    createImage: () => new FakeImage(),
    baseUrl: '',
  });

  return { view, log: screen.recording.log };
}

function renderMission(index, ticks = 2) {
  const { view, log } = recordedView();
  const game = createTestGame();
  selectMission(game, index);
  startPlay(game);
  runTicks(game, ticks);
  log.length = 0;
  renderFrame(game, view);

  return { view, log, game, mission: MISSIONS[index] };
}

// roads laid from tile kits (or that start on one, as the Tonle Sap's village does) have zone plates and kits in place of a road's far plate and cross-section
const PAINTED = MISSIONS.filter((mission) => !mission.zones[0].tiles);

describe('the scenery of each mission', () => {
  it('paints every road with layers of its own, and lets go of the road before it', () => {
    const { view } = recordedView();
    const game = createTestGame();
    for (const mission of MISSIONS) {
      expect(PAINTED_BACKDROPS[mission.theme], mission.name).toBeDefined();
      selectMission(game, mission.index);
      startPlay(game);
      runTicks(game, 2);
      renderFrame(game, view);
      expect(Object.keys(view.backdrops), mission.name).toContain(mission.theme);
      expect(Object.keys(view.backdrops).length, mission.name).toBeLessThanOrEqual(2);
    }
  });

  it('draws every layer of a painted road, far plate first, before the fighters', () => {
    for (const mission of PAINTED) {
      const { log } = renderMission(mission.index);
      const { folder } = PAINTED_BACKDROPS[mission.theme];
      // a road of zone scenes has a near layer of each zone's own, named for it
      const layerCalls = log.filter(
        (call) => call.includes('img(back.png)') || /img\([\w-]*near\.png\)/.test(call),
      );
      expect(layerCalls.length, mission.name).toBeGreaterThanOrEqual(2);
      expect(layerCalls[0], `${mission.name} in ${folder}`).toContain('img(back.png)');
    }
  });

  it('keeps the air of a painted road moving while the camera stands still', () => {
    for (const mission of MISSIONS) {
      const first = renderMission(mission.index, 2).log.join('|');
      const later = renderMission(mission.index, 90).log.join('|');
      expect(later, mission.name).not.toBe(first);
    }
  });

  it('leaves the forest out of its own outpost, turned round, and past the last of its trunks', () => {
    const canyon = MISSIONS.find((mission) => mission.theme === 'sandstormPass');
    const { log } = renderMission(canyon.index);
    for (const image of ['sandstorm-pass-out.png', 'edge.png', 'back.png', 'near.png']) {
      expect(
        log.some((call) => call.includes(`img(${image})`)),
        image,
      ).toBe(true);
    }

    expect(log.some((call) => call.includes('img(sandstorm-pass.png)'))).toBe(false);
  });

  it('paints a road of tiles from each zone own plate and kit', () => {
    for (const mission of MISSIONS.filter((one) => !PAINTED.includes(one))) {
      const { log } = renderMission(mission.index);
      const { scenes, tileKits } = PAINTED_BACKDROPS[mission.theme];
      // a road with many pictures keeps each zone's in a folder of its own
      const plate = scenes[mission.zones[0].scene].plate.name.split('/').pop();
      const kit = mission.zones[0].tiles.kit;

      expect(
        log.some((call) => call.includes(`img(${plate}.png)`)),
        mission.name,
      ).toBe(true);
      expect(
        tileKits.map((each) => each.name ?? each),
        mission.name,
      ).toContain(kit);
      expect(
        log.some((call) => call.includes('img(ground.png)')),
        mission.name,
      ).toBe(false);
    }
  });

  it('closes the canyon at its outpost and lets the forest fall behind', () => {
    const canyon = MISSIONS.find((mission) => mission.theme === 'sandstormPass');
    const { view, log, game } = renderMission(canyon.index);
    game.camera.x = canyon.length - 384;
    log.length = 0;
    renderFrame(game, view);
    expect(log.some((call) => call.includes('img(sandstorm-pass.png)'))).toBe(true);
    expect(log.some((call) => call.includes('img(edge.png)'))).toBe(false);
  });

  it('lays every road from its painted cross-section', () => {
    for (const mission of PAINTED) {
      expect(
        renderMission(mission.index).log.some((call) => call.includes('img(ground.png)')),
        mission.name,
      ).toBe(true);
    }
  });
});
