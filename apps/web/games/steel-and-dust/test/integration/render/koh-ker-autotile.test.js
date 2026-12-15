import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createView } from '../../../src/render/create-view.js';
import { renderFrame } from '../../../src/render/render-frame.js';
import { surfaceOf } from '../../../src/render/tiles/tile-ground.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { FakeImage } from '../../support/fake-image.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const kohKer = MISSIONS.find((mission) => mission.theme === 'kohKer');
const MATERIALS = [['earth'], ['laterite', 'earth'], ['sandstone'], ['upper'], ['summit']];
const KIT_DRAW = /^drawImage\(img\((kit-[\w-]+\.png)\),(.*)\)$/;

// Koh Ker drawn with the camera in zone `index`, and every canvas the frame made on the way
function renderZone(index, offset = 160) {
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
    createImage: () => new FakeImage(),
    baseUrl: '',
  });

  const game = createTestGame();
  selectMission(game, kohKer.index);
  startPlay(game);
  runTicks(game, 2);
  game.camera.x = kohKer.zones[index].left + offset;

  renderFrame(game, view);

  const laid = canvases.find((canvas) => kitDrawsOf(canvas).some(({ args }) => args[3] === 8));

  return { game, kitDraws: canvases.flatMap(kitDrawsOf), laid: laid.recording.log, canvas: laid };
}

// the draws out of a kit's own picture on a canvas: the kit's file, and [sx, sy, sw, sh, x, y]
function kitDrawsOf(canvas) {
  return (canvas.recording?.log ?? [])
    .map((call) => call.match(KIT_DRAW))
    .filter(Boolean)
    .map(([, file, args]) => ({ file, args: args.split(',').map(Number) }));
}

describe("Koh Ker's autotiled ground", () => {
  it("lays every zone from its own materials, the road all earth, the moat's bank too", () => {
    MATERIALS.forEach((materials, index) => {
      const blocks = renderZone(index).kitDraws.filter(({ args }) => args[3] === 8);
      const files = materials.map((material) => `kit-auto-${material}.png`);

      expect(new Set(blocks.map(({ file }) => file))).toEqual(new Set(files));
    });
  });

  it("draws the Lower Tiers in half blocks, quarters and lips on the world's own grid", () => {
    const { kitDraws } = renderZone(2);
    const sizes = new Set(kitDraws.map(({ args }) => `${args[2]}x${args[3]}`));

    expect([...sizes].sort()).toEqual(['16x16', '16x8', '8x8']);
    expect(kitDraws.every(({ args }) => args[4] % 8 === 0 && args[5] % 8 === 0)).toBe(true);
  });

  it('puts the top of every column on the ground the fighters stand on', () => {
    const { game, kitDraws } = renderZone(2);
    const zone = kohKer.zones[2];
    const halves = kitDraws.filter(({ args }) => args[3] === 8 || args[2] === 8);
    const topAt = (x) =>
      Math.min(...halves.filter(({ args }) => args[4] === x).map(({ args }) => args[5]));
    const columns = Array.from(
      { length: VIEW_WIDTH / 16 },
      (_, i) => Math.floor(zone.left / 16) + 4 + i,
    );
    const tops = columns.map((column) => [topAt(column * 16), surfaceOf(game.terrain, column)]);

    expect(tops.filter(([drawn, ground]) => drawn !== ground)).toEqual([]);
  });

  it('stands the dressing over the lips of the tops, never under their blades', () => {
    const { laid } = renderZone(0);
    const lastLip = laid.findLastIndex((call) => /kit-auto-.*,0,16,16,/.test(call));
    const grass = laid.findIndex((call) => call.startsWith('drawImage(img(rd-grass.png)'));

    expect(lastLip).toBeGreaterThan(0);
    expect(grass).toBeGreaterThan(lastLip);
  });

  it("closes the road's half steps with the kit's risers and its drops with its corners", () => {
    const { kitDraws } = renderZone(0);
    const rows = new Set(kitDraws.filter(({ args }) => args[3] === 8).map(({ args }) => args[1]));

    expect(rows).toContain(160);
    expect(rows).toContain(16);
  });

  it('carries its ground two screens on below its own, so a ride never brings it in as a slab', () => {
    const { canvas } = renderZone(2);
    const lowest = Math.max(...kitDrawsOf(canvas).map(({ args }) => args[5]));

    expect(canvas.height).toBe(VIEW_HEIGHT * 3);
    expect(lowest).toBeGreaterThanOrEqual(VIEW_HEIGHT * 3 - 8);
  });
});
