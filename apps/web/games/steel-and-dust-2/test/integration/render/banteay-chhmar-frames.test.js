import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT } from '../../../src/config.js';
import { WALL_SOLDIER_COLORS } from '../../../src/art/wall-soldier-colors.js';
import { BANTEAY_CHHMAR_ECLIPSE } from '../../../src/data/backdrops/banteay-chhmar-eclipse.js';
import { BC_ROPEWAY } from '../../../src/data/backdrops/banteay-chhmar-ropeway.js';
import { WAKING, YIELDING } from '../../../src/data/wall-soldiers.js';
import { createView } from '../../../src/render/create-view.js';
import { renderFrame } from '../../../src/render/render-frame.js';
import { rideLayout } from '../../../src/render/ride/ride-layout.js';
import { loadEclipse } from '../../../src/render/scene/eclipse/load-eclipse.js';
import { lightNow } from '../../../src/render/scene/eclipse/light-now.js';
import { isRiding } from '../../../src/sim/stage/exits.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { FakeImage } from '../../support/fake-image.js';
import { banteayChhmar, duelWithHiveTitan, sanctuary } from '../../support/hive-titan-duel.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { clearedZoneGame, stand } from '../../support/ride-game.js';
import { routeGame, startAt } from '../../support/route-walker.js';
import { runTicks } from '../../support/test-game.js';

const GATE = 'banteay-chhmar-gate.png';
const ZONES = { baray: 0, moat: 2, gallery: 3, heart: 5, sanctuary: 6 };

function createCanvas(width, height) {
  return Object.assign(new RecordingCanvas(), { width, height });
}

// the calls of one whole frame, once the road's pictures are in
function frameOf(game) {
  const screen = createCanvas(768, 432);
  const view = createView({
    context: screen.getContext('2d'),
    createCanvas,
    createImage: () => new FakeImage(),
    baseUrl: '',
  });
  renderFrame(game, view);
  const { log } = screen.recording;
  log.length = 0;
  renderFrame(game, view);

  return [...log];
}

function standingIn(scene, offset) {
  const { game, zone } = routeGame('banteayChhmar', ZONES[scene]);
  startAt(game, zone.left + offset);

  return game;
}

function withSoldier(state) {
  const game = standingIn('baray', 500);
  spawnEnemy(game, 'stonespear', 1);
  const soldier = game.fighters.find(({ side }) => side === 'enemy');
  Object.assign(soldier, { x: game.player.x + 60, y: game.player.y, airborne: false, ...state });

  return { game, soldier };
}

const startOf = (parts, name) => {
  const index = parts.findIndex(([part]) => part === name);

  return parts.slice(0, index).reduce((sum, [, ticks]) => sum + ticks, 1);
};

const inPart = (parts, name) => ({ parts, time: startOf(parts, name) + 12 });
const picturesOf = (log, file) => log.filter((call) => call.startsWith(`drawImage(img(${file})`));
const firstOf = (log, file) => log.findIndex((call) => call.startsWith(`drawImage(img(${file})`));

describe("a frame of Banteay Chhmar's road", () => {
  it('has its swinging block where the hero can see it', () => {
    const [block] = banteayChhmar.swingBlocks;
    const { game } = routeGame('banteayChhmar', 4);
    startAt(game, block.x - 60);

    expect(frameOf(game).some((call) => call.includes(`img(${block.piece}`))).toBe(true);
  });

  it('has the slab the war boat came out of by the water gate', () => {
    expect(picturesOf(frameOf(standingIn('moat', 900)), 'bc-warboat-panel.png')).toHaveLength(1);
  });

  it('has the edges of its stones rimmed by the last of the sun', () => {
    const game = standingIn('heart', 500);
    const backdrop = { eclipse: loadEclipse({ createCanvas }, BANTEAY_CHHMAR_ECLIPSE) };
    const cameraX = Math.round(game.camera.x);
    const { rim } = lightNow({ game, mission: banteayChhmar, backdrop, cameraX });
    const log = frameOf(game);
    const rimmed = log.indexOf(`globalAlpha=${rim}`);

    expect(rim).toBeGreaterThan(0);
    expect(rimmed).toBeGreaterThan(-1);
    expect(log[rimmed + 1]).toMatch(/^drawImage\(canvas\(/);
  });

  it('lies in the light of its eclipse, laid over the road in one picture', () => {
    const log = frameOf(standingIn('gallery', 500));
    const laid = log.lastIndexOf('globalCompositeOperation=multiply');

    expect(log.slice(laid, laid + 3).at(-1)).toMatch(/^drawImage\(canvas\(.*,0,0\)$/);
  });
});

describe('the way down the great wall', () => {
  it("cuts the gallery off at its own screen's foot, so the wall shows under it", () => {
    const { game, exit } = clearedZoneGame('lift', { theme: 'banteayChhmar' });
    stand(game, game.player, exit.x + exit.width / 2);
    for (let i = 0; i < 300 && !isRiding(game); i++) {
      runTicks(game, 1);
    }

    runTicks(game, 150);
    const log = frameOf(game);
    const { direction, scroll } = rideLayout(game.stage.exit, BC_ROPEWAY);
    const foot = direction * scroll + VIEW_HEIGHT;
    const cuts = log
      .filter((call) => call.startsWith('rect(0,'))
      .map((call) => call.slice('rect('.length, -1).split(',').map(Number));

    expect(foot).toBeLessThan(VIEW_HEIGHT);
    expect(cuts.some(([, top, , height]) => top + height === foot)).toBe(true);
  });
});

describe('a stone soldier in a frame', () => {
  const FILE = 'stone-spear.png';

  it('is drawn with the wall while he is still in it, and not on the road too', () => {
    const awake = withSoldier({});
    const inWall = withSoldier({ inStone: inPart(WAKING, 'seam') });

    expect(picturesOf(frameOf(awake.game), FILE).length).toBeGreaterThan(0);
    expect(picturesOf(frameOf(inWall.game), FILE)).toEqual([]);
  });

  it('goes to light from his feet up, which leaves for the wall', () => {
    const { game, soldier } = withSoldier({ goingHome: inPart(YIELDING, 'light') });
    const log = frameOf(game);
    const line = new RegExp(`^rect\\(${soldier.x - 60},-?\\d+,120,2\\)$`);

    expect(log.some((call) => line.test(call))).toBe(true);
    expect(log).toContain(`fillStyle=${WALL_SOLDIER_COLORS.motes[2]}`);
  });

  it('glows once a drum has quickened him', () => {
    const added = (state) =>
      frameOf(withSoldier(state).game).filter(
        (call) => call === 'globalCompositeOperation=lighter',
      );

    expect(added({ quickened: 60 }).length).toBe(added({}).length + 1);
  });
});

describe('the end of the road', () => {
  it('has the gongs of the Hive Titan standing in his place before he comes', () => {
    expect(picturesOf(frameOf(standingIn('sanctuary', 60)), 'hiveTitanGong.png')).toHaveLength(2);
  });

  it('has him behind the terrace, and once', () => {
    const log = frameOf(duelWithHiveTitan());

    expect(firstOf(log, 'hiveTitanGong.png')).toBeLessThan(firstOf(log, 'hiveTitan.png'));
  });

  it('has the leaves of its gate and the flame of its bowl over the door', () => {
    const log = frameOf(standingIn('sanctuary', sanctuary.right - sanctuary.left - 180));

    expect(firstOf(log, 'banteay-chhmar.png')).toBeGreaterThan(-1);
    expect(firstOf(log, 'banteay-chhmar.png')).toBeLessThan(firstOf(log, GATE));
    expect(picturesOf(log, GATE)).toHaveLength(2);
  });
});
