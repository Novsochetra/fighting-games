import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { GROUND_Y, VIEW_WIDTH } from '../../../src/config.js';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';
import { createView } from '../../../src/render/create-view.js';
import { renderFrame } from '../../../src/render/render-frame.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { FakeImage } from '../../support/fake-image.js';
import { pngSize } from '../../support/png-size.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const GAME_ROOT = fileURLToPath(new URL('../../../', import.meta.url));
const angkor = MISSIONS.find((mission) => mission.theme === 'angkorWat');
const bayon = MISSIONS.find((mission) => mission.theme === 'bayon');

function createCanvas(width, height) {
  return Object.assign(new RecordingCanvas(), { width, height });
}

// a temple road drawn with the camera parked at cameraX
function renderAt(mission, cameraX) {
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
  game.camera.x = cameraX;
  screen.recording.log.length = 0;
  renderFrame(game, view);

  return screen.recording.log;
}

function drawsOf(log, name) {
  return log
    .filter((call) => call.startsWith(`drawImage(img(${name})`))
    .map((call) => call.slice(10, -1).split(',').slice(1).map(Number));
}

describe('the temple roads', () => {
  it("walk on from Warden's Fortress, Angkor Wat at dawn and then the Bayon at dusk, on to the lake", () => {
    expect([angkor.number, bayon.number]).toEqual([11, 12]);
    expect(MISSIONS[angkor.index - 1].theme).toBe('wardenFortress');
    expect(MISSIONS[bayon.index + 1].theme).toBe('tonleSap');
  });

  for (const temple of [angkor, bayon]) {
    const before = MISSIONS[temple.index - 1];
    const { folder } = PAINTED_BACKDROPS[temple.theme];
    const wayIn = PAINTED_BACKDROPS[temple.theme].layers.find((layer) => layer.once);

    it(`open ${temple.name} on its own door turned round and the last of ${before.name}'s road`, () => {
      expect(temple.entry).toBe(`${temple.endWall}Out`);
      const log = renderAt(temple, 0);
      expect(drawsOf(log, PROP_SPRITES[temple.entry].file.split('/').at(-1))).toHaveLength(1);
      const [[startX]] = drawsOf(log, `${wayIn.name}.png`);
      expect(startX).toBe(0);
      const { width } = pngSize(join(GAME_ROOT, `assets/backdrops/${folder}/${wayIn.name}.png`));
      const gone = Math.ceil(width / wayIn.parallax) + 1;
      expect(drawsOf(renderAt(temple, gone), `${wayIn.name}.png`)).toEqual([]);
    });

    it(`show ${temple.name}'s temple door on the last screen, cut by the road's end`, () => {
      const lastCamera = temple.length - VIEW_WIDTH;
      const door = temple.props.at(-1);
      const { file, feetY, paintedRight } = PROP_SPRITES[door.kind];
      expect(door.kind).toBe(`${temple.theme}Door`);
      const [[x, y]] = drawsOf(renderAt(temple, lastCamera), file.split('/').at(-1));
      expect(x).toBeGreaterThanOrEqual(lastCamera);
      expect(Math.abs(x + paintedRight / 2 - temple.length)).toBeLessThanOrEqual(0.5);
      expect(Math.abs(y + feetY / 2 - door.y)).toBeLessThanOrEqual(0.5);
    });
  }

  it("raises Angkor Wat's sanctuary 16px above the road for the Naga Raja", () => {
    const sanctuary = angkor.zones.at(-1);
    expect(sanctuary.boss).toBe('naga');
    expect(groundAt(angkor.terrain, sanctuary.left)).toBe(GROUND_Y - 16);
    expect(groundAt(angkor.terrain, angkor.length - 1)).toBe(GROUND_Y - 16);
  });

  it("hangs the Bayon's canopy of fig roots over the fighters", () => {
    const log = renderAt(bayon, 0);
    const lastHero = log.findLastIndex((call) => call.includes('img(hero_'));
    const canopy = log.findIndex((call) => call.startsWith('drawImage(img(canopy.png)'));
    expect(canopy).toBeGreaterThan(lastHero);
  });
});
