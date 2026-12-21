import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { zoneStartX } from '../../../dev/tour/src/timeline/road.js';
import { GROUND_Y } from '../../../src/config.js';
import { FALLING_BLOCK } from '../../../src/data/falling-blocks.js';
import { TA_PROHM as BACKDROP } from '../../../src/data/backdrops/ta-prohm.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { GALLERY_ROOF } from '../../../src/data/missions/specs/15-ta-prohm-roof.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { runTicks } from '../../support/test-game.js';
import { clearedZoneGame, stand } from '../../support/ride-game.js';
import { routeGame, startAt } from '../../support/route-walker.js';
import { pngSize } from '../../support/png-size.js';

const TA_PROHM = MISSIONS.find((mission) => mission.theme === 'taProhm');
const ROOF_TOP = 96;

const sizeOf = (file) =>
  pngSize(
    fileURLToPath(new URL(`../../../assets/backdrops/ta-prohm/${file}.png`, import.meta.url)),
  );

const riseOf = ({ y }) => GROUND_Y - y;

describe('Ta Prohm, as the second round of notes from the map tour found it', () => {
  it('starts the Gallery Roof on the tour where the lift sets the heroes down', () => {
    const { game, exit } = clearedZoneGame('lift');
    stand(game, game.player, exit.x + exit.width / 2);
    runTicks(game, exit.ride + 60);

    expect(zoneStartX(TA_PROHM, 2)).toBe(Math.round(game.player.x));
  });

  it('drops the very stone the root holds, from its grip', () => {
    const [held] = routeGame('taProhm', 1).game.fallingBlocks;
    const { hanger, block } = BACKDROP.fallingBlocks;

    expect(held.y - held.ceiling).toBe(sizeOf(hanger).height);
    expect(sizeOf(hanger).height).toBe(FALLING_BLOCK.held);
    expect(sizeOf(block)).toMatchObject({
      width: FALLING_BLOCK.stays,
      height: FALLING_BLOCK.stays,
    });
  });

  it("makes the low gallery's roof a deck level with the ridge before it, as its wall is drawn", () => {
    const roof = GALLERY_ROOF.platforms.find((deck) => deck.roof);
    const ridge = GALLERY_ROOF.ground.findLast(([at]) => at <= roof.at - 1);
    const [, floor] = GALLERY_ROOF.ground.filter(([at]) => at === roof.at).at(-1);
    const wall = sizeOf('gallery-wall');

    expect(roof.top).toBe(ridge[1]);
    expect([roof.width, roof.top - floor]).toEqual([wall.width, wall.height]);
  });

  it('lets a raider run over the roof after the hero', () => {
    const { game, at } = routeGame('taProhm', 2);
    startAt(game, at(980), { onDeck: true });
    game.arena = { left: at(600), right: at(1240) };
    game.camera.x = at(760);
    spawnEnemy(game, 'knife', -1);
    const raider = game.fighters.at(-1);
    Object.assign(raider, { x: at(770), entering: false });
    raider.y = floorBelow(game.terrain, raider.x, -Infinity);

    const rises = new Set();
    for (let i = 0; i < 400 && raider.x < at(920); i++) {
      runTicks(game, 1);
      rises.add(riseOf(raider));
    }

    expect(raider.x).toBeGreaterThanOrEqual(at(920));
    expect([...rises]).toEqual([ROOF_TOP]);
  });

  it('brings raiders in the gallery up onto its roof, to a hero who stands there', () => {
    const { game, at } = routeGame('taProhm', 2);
    startAt(game, at(960), { onDeck: true });
    game.arena = { left: at(600), right: at(1240) };
    game.camera.x = at(700);

    ['knife', 'sling', 'scrapper'].forEach((kind, i) => {
      spawnEnemy(game, kind, -1);
      const x = at(830 + i * 20);
      Object.assign(game.fighters.at(-1), { x, y: GROUND_Y - 16, entering: false });
    });

    const raiders = game.fighters.filter(({ side }) => side === 'enemy');
    const upThere = new Set();
    for (let i = 0; i < 200; i++) {
      runTicks(game, 1);
      raiders
        .filter((raider) => riseOf(raider) === ROOF_TOP)
        .forEach(({ kind }) => upThere.add(kind));
    }

    expect([...upThere].sort()).toEqual(['knife', 'scrapper', 'sling']);
  });

  it("hangs both stones past the roof's end, one jump after the other", () => {
    const roof = GALLERY_ROOF.platforms.find((deck) => deck.roof);
    const stones = GALLERY_ROOF.platforms.filter(({ kind }) => kind === 'hangingStone').slice(0, 2);
    const starts = [roof, stones[0]].map(({ at, width }) => at + width);

    stones.forEach(({ at }, i) => {
      expect(at - starts[i]).toBeGreaterThan(0);
      expect(at - starts[i]).toBeLessThanOrEqual(40);
    });
  });
});
