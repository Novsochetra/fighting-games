import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createPainter } from '../../../src/render/painter.js';
import { drawBoatLanes } from '../../../src/render/scene/boat-lanes.js';
import { loadBoatSprites } from '../../../src/render/scene/boats.js';
import { loadLakeSprites } from '../../../src/render/scene/lake-sprites.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { waterAt } from '../../../src/sim/stage/terrain.js';
import { FakeImage } from '../../support/fake-image.js';
import { createChaseGame } from '../../support/lake-game.js';
import { createRecordingContext } from '../../support/recording-canvas.js';
import { createTestGame } from '../../support/test-game.js';

const TONLE_SAP = MISSIONS.findIndex((mission) => mission.theme === 'tonleSap');
const CHASE = MISSIONS[TONLE_SAP].zones.findIndex((zone) => zone.lake);

const overLake = (game, x, width) => {
  const water = waterAt(game.terrain, x);

  return Boolean(water?.lake) && x + width <= water.to;
};

// the convoy a little way out from the market pier, the hero on its rearmost boat and the pier
// still on screen behind him: that boat's berth lies over the lake, the screen's left edge over the
// pier
const OUT_FROM_THE_PIER = 50;

function leavingThePier() {
  const game = createTestGame();
  selectMission(game, TONLE_SAP);
  startPlay(game);

  const convoy = game.boats.filter((boat) => !boat.raiders);
  convoy.forEach((boat) => {
    boat.x += OUT_FROM_THE_PIER;
  });

  const [rear] = convoy;
  Object.assign(game.player, { x: rear.x + 20, y: rear.y, facing: 1 });

  const zone = MISSIONS[TONLE_SAP].zones[CHASE];
  Object.assign(game.stage, { zoneIndex: CHASE, waveIndex: 0, spawnQueue: [] });
  game.arena = { left: zone.left, right: zone.right };
  game.camera.x = rear.x - 60;

  return game;
}

describe('the Tonle Sap stage, as the second Fable review found it', () => {
  it("never races a raiders' engine boat in across the market pier's deck", () => {
    const game = leavingThePier();
    launchRaiderBoat(game, { kind: 'knife', side: -1 });

    const boat = game.boats.at(-1);

    expect(overLake(game, boat.x, boat.width), `starts at ${boat.x}`).toBe(true);
  });

  it("lays a raider's bow spray under the convoy's decks, never on them", () => {
    const { game } = createChaseGame();
    launchRaiderBoat(game, { kind: 'knife', side: 1 });
    game.boats.at(-1).x = game.camera.x + 200;

    const images = { createImage: () => new FakeImage(), baseUrl: '' };
    const { context, log } = createRecordingContext(null);
    drawBoatLanes(createPainter(context), {
      game,
      cameraX: game.camera.x,
      boatSheets: loadBoatSprites(images),
      lakeSheets: loadLakeSprites(images),
      drawRider: () => {},
    });

    const drawn = (file) => log.flatMap((line, i) => (line.includes(`img(${file})`) ? [i] : []));
    const [raiderSpray] = drawn('spray.png');
    const convoyHulls = [...drawn('longboat.png'), ...drawn('ferry.png')];

    expect(raiderSpray).toBeLessThan(Math.min(...convoyHulls));
  });
});
