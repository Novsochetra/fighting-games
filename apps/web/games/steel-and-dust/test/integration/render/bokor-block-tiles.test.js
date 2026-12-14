import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createView } from '../../../src/render/create-view.js';
import { renderFrame } from '../../../src/render/render-frame.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { FakeImage } from '../../support/fake-image.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const BOKOR = MISSIONS.find((mission) => mission.theme === 'bokor');
const BLOCK = 'block-bk-road.png';

class MissingBlockImage extends FakeImage {
  set src(value) {
    if (value.endsWith(BLOCK)) {
      this.onerror?.();
      return;
    }

    super.src = value;
  }
}

// the ground is laid once into a canvas of its own, so what laid it is read off those canvases
function laidStretches(Image, cameraX = 0) {
  const canvases = [];
  const createCanvas = (width, height) => {
    const canvas = Object.assign(new RecordingCanvas(), { width, height });
    canvases.push(canvas);

    return canvas;
  };
  const screen = createCanvas(768, 432);
  const view = createView({
    context: screen.getContext('2d'),
    createCanvas,
    createImage: () => new Image(),
    baseUrl: '',
  });

  const game = createTestGame();
  selectMission(game, BOKOR.index);
  startPlay(game);
  runTicks(game, 2);
  game.camera.x = cameraX;
  renderFrame(game, view);

  return canvases
    .filter((canvas) => canvas !== screen && canvas.width > 768 && canvas.recording)
    .map((canvas) => canvas.recording.log);
}

const draws = (logs, file) => logs.some((log) => log.some((call) => call.includes(`img(${file})`)));
// the kit still lends its back wall (its last row, from y 112); any other row of it is the ground
const BACK_ROW = 112;
const kitRow = (call) => call.match(/img\(kit-bk-road\.png\),\d+,(\d+),/)?.[1];
const kitGround = (logs) =>
  logs.some((log) => log.some((call) => kitRow(call) && Number(kitRow(call)) !== BACK_ROW));

describe('Bokor’s Cliff Road', () => {
  it('lays its ground from the one block tile, not from the kit’s cells', () => {
    const logs = laidStretches(FakeImage);

    expect(logs.length).toBeGreaterThan(0);
    expect(draws(logs, BLOCK)).toBe(true);
    expect(kitGround(logs)).toBe(false);
  });

  it('lays its ground from the kit’s cells when the block tile never loads', () => {
    const logs = laidStretches(MissingBlockImage);

    expect(draws(logs, BLOCK)).toBe(false);
    expect(kitGround(logs)).toBe(true);
  });
});

describe.each(BOKOR.zones)('Bokor’s $label', (zone) => {
  it('lays its ground from its own kit’s block tile', () => {
    const logs = laidStretches(FakeImage, zone.left);

    expect(draws(logs, `block-${zone.tiles.kit}.png`)).toBe(true);
  });
});
