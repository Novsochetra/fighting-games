import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { GROUND_Y, VIEW_WIDTH } from '../../../src/config.js';
import { TA_PROHM as BACKDROP } from '../../../src/data/backdrops/ta-prohm.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { GALLERY_ROOF } from '../../../src/data/missions/specs/15-ta-prohm-roof.js';
import { ROOT_TUNNELS } from '../../../src/data/missions/specs/15-ta-prohm-tunnels.js';
import { cameraTarget } from '../../../src/sim/stage/camera.js';
import { clearedZoneGame, stand } from '../../support/ride-game.js';
import { pngSize } from '../../support/png-size.js';
import { runTicks } from '../../support/test-game.js';

const CELL = 8;
const TA_PROHM = MISSIONS.find((mission) => mission.theme === 'taProhm');
const ROOF = TA_PROHM.zones[2];

const sizeOf = (file) =>
  pngSize(
    fileURLToPath(new URL(`../../../assets/backdrops/ta-prohm/${file}.png`, import.meta.url)),
  );

describe('the way up to the Gallery Roof and the roof, as the notes from the map tour found them', () => {
  it('lands the lift where the camera keeps the hero, so the road does not slide away after it', () => {
    const { game, exit } = clearedZoneGame('lift');
    stand(game, game.player, exit.x + exit.width / 2);
    runTicks(game, exit.ride + 60);

    expect(game.stage.zoneIndex).toBe(2);
    expect(Math.abs(cameraTarget(game) - game.camera.x)).toBeLessThanOrEqual(CELL);
    expect(game.player.x - game.camera.x).toBeLessThan(VIEW_WIDTH / 2);
  });

  it("cuts no black hole in the roof's stones for the lift", () => {
    expect(TA_PROHM.zones[1].exit.opening).toBe(false);
  });

  it('has a wall behind every hole in the stone over the tunnels, so none shows a square of sky', () => {
    const { blocks, backs } = ROOT_TUNNELS;
    const holes = blocks.slice(1).map(([from], i) => [blocks[i][1], from]);
    const open = holes.filter(([from, to]) => to > from);
    const walled = (x) =>
      backs.some(([from, to, top]) => from <= x && x < to && top >= blocks[0][2]);

    expect(open.length).toBeGreaterThan(0);
    for (const [from, to] of open) {
      const columns = Array.from({ length: (to - from) / CELL }, (_, i) => from + i * CELL);
      expect(
        columns.filter((x) => !walled(x)),
        `${from} to ${to}`,
      ).toEqual([]);
    }
  });

  it('carries the leaves in and out with its rides, not in one frame', () => {
    const { yardFall, rootLift } = BACKDROP.rides;

    expect([yardFall.carryFronts, rootLift.carryFronts]).toEqual([true, true]);
  });

  it('starts and ends the vines before the shaft in points, each stretch joined to the next', () => {
    const { shaft } = BACKDROP.rides.rootLift;
    const [tips, vines, ends] = shaft.layers.filter(({ front }) => front);
    const [tipsSize, vinesSize] = [tips, vines].map(({ name }) => sizeOf(name));
    const copies = Math.ceil((shaft.height - vines.from) / vinesSize.height);

    expect([tips.name, ends.name]).toEqual(['shaft-front-tips', 'shaft-front-ends']);
    expect(tips.from ?? 0).toBe(0);
    expect(vines.from).toBe(tipsSize.height);
    expect(ends.from).toBe(vines.from + copies * vinesSize.height);
  });

  it("stands the roof's banks and steps on the edges of its tiles, where they are drawn", () => {
    const edges = GALLERY_ROOF.ground.map(([at]) => ROOF.left + at).filter((x) => x > ROOF.left);
    const drawn = edges.filter((x) => x < ROOF.left + 1800);

    expect(drawn.filter((x) => x % CELL)).toEqual([]);
  });

  it('fills the gap with the root bridge from bank to bank, and no more', () => {
    const [[from, to]] = GALLERY_ROOF.moats;
    const bridge = GALLERY_ROOF.platforms.find(({ kind }) => kind === 'rootBridge');

    expect([bridge.at, bridge.at + bridge.width]).toEqual([from, to]);
    expect(sizeOf(BACKDROP.decks.rootBridge.file).width).toBe(to - from);
  });

  it('fills the roofless gallery with one whole wall, and has no loose stones over it', () => {
    const [at] = GALLERY_ROOF.dress.find(([, name]) => name === 'gallery-wall');
    const [end] = GALLERY_ROOF.ground.find(([x]) => x > at);

    expect(sizeOf('gallery-wall').width).toBe(end - at);
    expect(GALLERY_ROOF.backs).toBeUndefined();
    expect(GALLERY_ROOF.fallingPlanks).toBeUndefined();
  });

  it('hangs its stones from ropes that run up out of the view', () => {
    const { walk } = BACKDROP.decks.hangingStone;
    const stones = GALLERY_ROOF.platforms.filter(({ kind }) => kind === 'hangingStone');

    expect(stones).toHaveLength(4);
    for (const { top } of stones) {
      expect(GROUND_Y - top - walk).toBeLessThan(-CELL);
    }
  });
});
