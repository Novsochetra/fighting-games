import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { GROUND_Y, VIEW_WIDTH } from '../../../src/config.js';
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

function createCanvas(width, height) {
  return Object.assign(new RecordingCanvas(), { width, height });
}

// the road drawn with the screen's middle at road x `middle`
function renderAt(middle) {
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

  game.camera.x = Math.min(middle, mission.length) - VIEW_WIDTH / 2;
  screen.recording.log.length = 0;
  renderFrame(game, view);

  return screen.recording.log;
}

const zoneMiddle = (zone) => (zone.left + zone.right) / 2;
const drawsOf = (log, file) =>
  log
    .filter((call) => call.startsWith(`drawImage(img(${file})`))
    .map((call) => Number(call.split(',')[1]));
const drawn = (log, file) => drawsOf(log, file).length > 0;
const widthOf = (name) =>
  pngSize(join(import.meta.dirname, `../../../assets/backdrops/phnom-kulen/${name}.png`)).width;

describe('Phnom Kulen, zone by zone', () => {
  mission.zones.forEach((zone) => {
    it(`shows ${zone.label} its own scene, and no other zone's across the middle`, () => {
      const log = renderAt(zoneMiddle(zone));
      const own = scenes[zone.scene];

      for (const layer of [...own.layers, ...own.fronts]) {
        expect(drawn(log, `${layer.name}.png`), layer.name).toBe(true);
      }

      for (const [name, scene] of Object.entries(scenes).filter(([key]) => key !== zone.scene)) {
        const near = scene.layers[0].name;
        for (const x of drawsOf(log, `${near}.png`)) {
          expect(x > VIEW_WIDTH / 2 || x + widthOf(near) < VIEW_WIDTH / 2, name).toBe(true);
        }
      }
    });
  });

  it('draws the trail gully, its stakes, crate and timber deck from the Kulen sheets', () => {
    const [trail] = mission.zones;
    const log = renderAt(trail.left + 250);

    for (const file of ['kulen-planks.png', 'kulen-fence.png', 'kulen-breakables.png']) {
      expect(drawn(log, file), file).toBe(true);
    }

    expect(drawn(log, 'oldtimber.png')).toBe(true);
    expect(drawn(log, 'breakables.png') || drawn(log, 'fence.png')).toBe(false);
  });

  it("cuts the trail gully from the road's own paving, under its shade, not from the earth below", () => {
    const [gully] = mission.terrain.water;
    const log = renderAt((gully.from + gully.to) / 2);
    const args = (call) =>
      call
        .slice(call.indexOf(')') + 2, -1)
        .split(',')
        .map(Number);
    // a draw of the whole image names only where it goes; a draw of a part, the part first
    const destX = (call) => args(call).at(args(call).length > 4 ? 4 : 0);
    const inBreach = (file) =>
      log.filter(
        (call) =>
          call.startsWith(`drawImage(img(${file})`) &&
          destX(call) >= gully.from &&
          destX(call) < gully.to,
      );
    const [shade] = inBreach('gully.png');
    // the paving runs as deep as the shade, from the screen's road line; the banks' grass tufts over
    // the edge and the road's own run far down at the breach's bed are drawn from it too
    const paving = inBreach('ground.png').filter(
      (call) => args(call)[5] === GROUND_Y && args(call)[3] === args(shade)[3],
    );

    expect(paving.length).toBeGreaterThan(0);
    expect(paving.every((call) => args(call)[1] === PAINTED_BACKDROPS.phnomKulen.groundTop)).toBe(
      true,
    );
    expect(log.indexOf(shade)).toBeGreaterThan(log.indexOf(paving.at(-1)));
    expect(args(shade).slice(0, 3)).toEqual([gully.from, GROUND_Y, gully.to - gully.from]);
    expect(inBreach('deep.png')).toEqual([]);
  });

  it('closes the road with the Kulen prasat behind the tiger', () => {
    expect(drawn(renderAt(mission.length - VIEW_WIDTH / 2), 'phnom-kulen.png')).toBe(true);
  });

  // the road's own ground is drawn too, clipped to what the zone's own leaves uncovered
  it('paves the river, the summit and the pool with their own ground, and not the trail', () => {
    const groundOf = (label) => {
      const zone = mission.zones.find((one) => one.label === label);
      const log = renderAt(zoneMiddle(zone));

      return ['ground-river', 'ground-summit', 'ground-pool'].filter((name) =>
        drawn(log, `${name}.png`),
      );
    };

    expect(groundOf('Kulen Trail')).toEqual([]);
    expect(groundOf('River of Lingas')).toEqual(['ground-river']);
    expect(groundOf('Summit Ruins')).toEqual(['ground-summit']);
    expect(groundOf("Tiger's Pool")).toEqual(['ground-pool']);
  });

  it('stands the log dam on the river and pours the great falls down the climb', () => {
    const [, river, climb] = mission.zones;

    expect(drawn(renderAt(river.left + 627), 'kulen-dam.png')).toBe(true);
    expect(drawn(renderAt(zoneMiddle(climb)), 'climb-falls.png')).toBe(true);
  });

  it("faces the river's carved steps with its own wet sandstone, not the trail's earth", () => {
    const river = mission.zones.find((zone) => zone.scene === 'river');

    expect(drawn(renderAt(river.left + 360), 'cliff-river.png')).toBe(true);
  });
});
