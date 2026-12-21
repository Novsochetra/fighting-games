import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createView } from '../../../src/render/create-view.js';
import { renderFrame } from '../../../src/render/render-frame.js';
import { rideColors } from '../../../src/render/ride/ride-colors.js';
import { updateFallingBlocks } from '../../../src/sim/hazards/falling-blocks.js';
import { knockProp } from '../../../src/sim/hazards/timber-props.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { FakeImage } from '../../support/fake-image.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { clearedZoneGame, stand } from '../../support/ride-game.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const TA_PROHM = MISSIONS.find((mission) => mission.theme === 'taProhm');
const SCENES = {
  yard: 'yard-plate',
  tunnels: 'tunnel-plate',
  roof: 'roof-plate',
  tree: 'vista-plate',
};

const createCanvas = (width, height) => Object.assign(new RecordingCanvas(), { width, height });

function recordedView(canvases = []) {
  const screen = createCanvas(768, 432);
  const view = createView({
    context: screen.getContext('2d'),

    createCanvas: (width, height) => {
      canvases.push(createCanvas(width, height));

      return canvases.at(-1);
    },

    createImage: () => new FakeImage(),
    baseUrl: '',
  });

  return { screen, view };
}

function render(game, { screen, view }) {
  renderFrame(game, view);
  screen.recording.log.length = 0;
  renderFrame(game, view);

  return screen.recording.log;
}

const drawn = (log, file) => log.some((call) => call.includes(`img(${file})`));
// the tiled ground of a stretch is laid once into a picture of its own, as wide as the stretch
const laidGround = (log) => log.some((call) => /drawImage\(canvas\(\d{3,}x216/.test(call));

describe('Ta Prohm, zone by zone', () => {
  TA_PROHM.zones.forEach((zone) => {
    it(`lays ${zone.label} from its own plate and tile kit`, () => {
      const game = createTestGame();
      selectMission(game, TA_PROHM.index);
      startPlay(game);
      runTicks(game, 2);
      game.camera.x = Math.max(zone.left, Math.min(zone.right - VIEW_WIDTH, zone.at));

      const log = render(game, recordedView());

      expect(drawn(log, `${SCENES[zone.scene]}.png`), zone.label).toBe(true);
      expect(laidGround(log), zone.label).toBe(true);
    });
  });

  it('shows the wall behind where bricks fell out of the ceiling, no block of the ceiling', () => {
    const game = createTestGame();
    selectMission(game, TA_PROHM.index);
    startPlay(game);
    const bricks = game.fallingBlocks.filter((block) => !block.stays);
    game.camera.x = bricks[0].x - 200;
    const canvases = [];
    const recorded = recordedView(canvases);
    render(game, recorded);

    const laidBefore = canvases.length;
    bricks.forEach((block) => Object.assign(block, { state: 'gone' }));
    render(game, recorded);

    const [behind, ...others] = canvases.slice(laidBefore);
    expect(others).toEqual([]);
    expect(drawn(behind.recording.log, 'back-roots.png')).toBe(true);
    expect(drawn(behind.recording.log, 'block-tpTunnel.png')).toBe(false);
  });

  it("drops the timber prop's own stone when it is knocked out, and leaves it on the broken wood", () => {
    const game = createTestGame();
    selectMission(game, TA_PROHM.index);
    startPlay(game);
    const [prop] = game.timberProps;
    game.camera.x = prop.x - VIEW_WIDTH / 2;
    const recorded = recordedView();

    const standing = [...render(game, recorded)];
    knockProp(game, prop);
    const stone = game.fallingBlocks.at(-1);
    while (stone.state === 'falling') {
      updateFallingBlocks(game);
    }

    const broken = render(game, recorded);

    const pictures = ['prop-loaded.png', 'prop-fallen.png', 'prop-stone.png'];
    expect(pictures.map((file) => drawn(standing, file))).toEqual([true, false, false]);
    expect(pictures.map((file) => drawn(broken, file))).toEqual([false, true, true]);
  });

  it('has a back wall behind every brick that can fall, so no hole opens on nothing', () => {
    const loose = TA_PROHM.fallingBlocks.filter((block) => !block.stays);
    const backs = TA_PROHM.zones.flatMap((zone) => zone.tiles.backs);
    const isBacked = ({ x, ceiling }) =>
      backs.some(
        (back) =>
          back.from <= x - 24 &&
          back.to >= x + 24 &&
          back.top < ceiling - 8 &&
          back.bottom > ceiling,
      );

    expect(loose.length).toBeGreaterThan(0);
    expect(loose.filter((block) => !isBacked(block))).toEqual([]);
  });

  it('lights the lift and marks the floor about to give, once their zones are cleared', () => {
    const arrowEdge = `fillStyle=${rideColors(TA_PROHM.theme).arrowEdge}`;
    for (const kind of ['lift', 'fall']) {
      const { game } = clearedZoneGame(kind);
      runTicks(game, 2);
      const recorded = recordedView();

      const open = [...render(game, recorded)];
      game.stage.exit = null;
      const closed = render(game, recorded);

      expect(open.includes(arrowEdge), kind).toBe(true);
      expect(closed.includes(arrowEdge), kind).toBe(false);
    }

    const { game } = clearedZoneGame('lift');

    const lift = render(game, recordedView());

    expect(drawn(lift, 'lift-lit.png')).toBe(true);
    expect(drawn(lift, 'lift-rope.png')).toBe(true);
  });

  it('opens the Great Tree door of itself once the boss is down', () => {
    const game = createTestGame();
    selectMission(game, TA_PROHM.index);
    startPlay(game);
    game.camera.x = TA_PROHM.length - VIEW_WIDTH;
    const recorded = recordedView();

    const shut = [...render(game, recorded)];
    game.lootTime = 1;
    const opened = render(game, recorded);

    expect(drawn(shut, 'tp-door.png')).toBe(true);
    expect(drawn(shut, 'tp-door-broken.png')).toBe(false);
    expect(drawn(opened, 'tp-door-broken.png')).toBe(true);
  });

  it('draws a ride: the shaft, both zones and the heroes on their carrier, its lotus lit', () => {
    const { game, exit } = clearedZoneGame('lift');
    stand(game, game.player, exit.x + 40);
    runTicks(game, Math.round(exit.ride / 2));

    const log = render(game, recordedView());

    const files = ['shaft-low.png', 'shaft-high.png', 'lift-lit.png', 'shaft-front.png'];
    for (const file of [...files, 'tunnel-plate.png', 'roof-plate.png']) {
      expect(drawn(log, file), file).toBe(true);
    }
  });
});
