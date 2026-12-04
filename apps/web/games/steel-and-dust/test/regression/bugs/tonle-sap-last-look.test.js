import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { LAKE_LIFE } from '../../../src/data/lake-life.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';
import { drawInDoorway, drawWallOverHero } from '../../../src/render/fighters/doorway.js';
import { drawSurfacing } from '../../../src/render/fighters/surfacing.js';
import { createPainter } from '../../../src/render/painter.js';
import { drawLakeLife } from '../../../src/render/scene/lake-life.js';
import { loadLakeSprites } from '../../../src/render/scene/lake-sprites.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { screenEdges } from '../../../src/sim/fighters/arena-bounds.js';
import { followFloor } from '../../../src/sim/fighters/terrain-motion.js';
import { equipWeapon, selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { stageClear } from '../../../src/sim/stage/stage-clear.js';
import { SURFACE_TICKS } from '../../../src/sim/stage/surfacing.js';
import { FakeImage } from '../../support/fake-image.js';
import { createChaseGame } from '../../support/lake-game.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { createRecordingContext } from '../../support/recording-canvas.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const TONLE_SAP = MISSIONS.length - 1;
const FAR = 2000;
const JAWS_AHEAD = 24;
// the road's deck shows this many screen pixels down to the water below a fighter's feet
const DECK_FACE = 8;

function inThePool() {
  const game = createTestGame();
  selectMission(game, TONLE_SAP);
  startPlay(game);

  const { zones } = MISSIONS[TONLE_SAP];
  const pool = zones.at(-1);
  Object.assign(game, { arena: { left: pool.left, right: pool.right }, fighters: [game.player] });
  Object.assign(game.stage, { zoneIndex: zones.length - 1, waveIndex: 99, spawnQueue: [] });
  game.camera.x = pool.left;
  game.player.x = pool.left + 200;
  followFloor(game.terrain, game.player);

  return game;
}

function recordingPainter() {
  const calls = [];
  const record =
    (name) =>
    (...args) =>
      calls.push([name, ...args]);
  const context = {};
  for (const name of ['save', 'beginPath', 'rect', 'clip', 'translate', 'restore', 'drawImage']) {
    context[name] = record(name);
  }

  return { painter: { context, alpha: record('alpha') }, calls, draw: record('draw') };
}

function goingIn(phase = 'enter', weapon = null) {
  const game = inThePool();
  if (weapon) {
    equipWeapon(game, weapon);
  }

  stageClear(game);
  while (game.gateRun?.phase !== phase) {
    runTicks(game, 1);
  }

  return game;
}

function liftOf(game) {
  const { painter, calls, draw } = recordingPainter();
  drawInDoorway(painter, { game, fighter: game.player }, draw);
  const [, , lift] = calls.find(([name]) => name === 'translate');

  return -lift;
}

describe('the Tonle Sap stage, as the last Fable review found it', () => {
  it("goes into the tower's door whole, up its sill's step, hidden only past the far jamb", () => {
    const game = goingIn();
    const { doorway } = MISSIONS[TONLE_SAP].wayOut;
    const { painter, calls, draw } = recordingPainter();

    drawInDoorway(painter, { game, fighter: game.player }, draw);

    expect(doorway.rise).toBe(9.5);
    expect(calls).toContainEqual(['translate', 0, -doorway.rise]);
    expect(calls).toContainEqual(['rect', doorway.right - FAR, -FAR, FAR, FAR * 2]);
    expect(calls).toContainEqual(['draw']);
  });

  it("starts up the sill's step from where a spear's lunge left the hero, with no pop", () => {
    const game = goingIn('through', 'spear');
    const lifts = [liftOf(game)];
    while (game.gateRun.phase === 'through') {
      runTicks(game, 1);
      lifts.push(liftOf(game));
    }

    expect(lifts[0]).toBe(0);
    expect(lifts.at(-1)).toBe(MISSIONS[TONLE_SAP].wayOut.doorway.rise);
    for (let i = 1; i < lifts.length; i++) {
      expect(lifts[i] - lifts[i - 1], `${i}`).toBeLessThan(5);
    }
  });

  it("draws the tower's far jamb again over the hero, and nothing of the wall left of it", () => {
    const game = goingIn();
    const { doorway } = MISSIONS[TONLE_SAP].wayOut;
    const { painter, calls } = recordingPainter();

    drawWallOverHero(painter, { game, sheets: { images: {}, ready: {} } });

    expect(calls).toContainEqual(['rect', doorway.right, -FAR, FAR, FAR * 2]);
  });

  it('raises the Crocodile King out of his pool inside the screen, not out of the tower', () => {
    const game = inThePool();
    spawnEnemy(game, 'crocKing', 1);
    const boss = game.boss;
    const { right } = screenEdges(game);

    expect(boss.x + boss.def.halfWidth * boss.scale).toBeLessThan(right);
    expect(boss.surfacing).toBe(SURFACE_TICKS);
    expect(hurtBox(boss)).toBeNull();

    runTicks(game, SURFACE_TICKS + 1);

    expect(boss.surfacing).toBe(0);
    expect(boss.entering).toBe(false);
    expect(hurtBox(boss)).not.toBeNull();
  });

  it("draws him coming up out of the water in front of the deck, never out of the tower's stone", () => {
    const { painter, calls, draw } = recordingPainter();
    const boss = { x: 300, y: 184, surfacing: SURFACE_TICKS / 2 };

    drawSurfacing(painter, boss, draw);

    const [, , top, , height] = calls.find(([name]) => name === 'rect');
    const [, , drop] = calls.find(([name]) => name === 'translate');
    expect(drop).toBeGreaterThan(0);
    expect(top + height).toBeGreaterThan(boss.y + DECK_FACE);
  });
});

// where a leaping fish is drawn, its frame left out: the move to its spot, whether it is turned,
// and where on the canvas its frame lands
function fishPlace(game, cameraX) {
  const { context, log } = createRecordingContext(null);
  const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });
  drawLakeLife(createPainter(context), { game, sheets, cameraX });
  const fish = log.findIndex((call) => call.includes('fish.png'));
  if (fish < 0) {
    return null;
  }

  const lands = log[fish].split(',').slice(5);

  return [...log.slice(fish - 2, fish), ...lands].join(' ');
}

function goldColumns(frame) {
  const { file, frameWidth, frameHeight, strips } = ENEMY_SPRITES.crocKing;
  const sheet = readPngAlpha(join(import.meta.dirname, '../../../assets/sprites/enemies', file));
  const isGold = ([red, green, blue]) => red > 170 && green > 110 && red - blue > 130;
  const top = strips.jawsRush.row * frameHeight;
  const left = frame * frameWidth;
  const columns = [];
  for (let x = left; x < left + frameWidth; x++) {
    const golds = Array.from({ length: frameHeight }, (_, y) => top + y).filter(
      (y) => sheet.alpha(x, y) > 0 && isGold(sheet.rgb(x, y)),
    );
    columns.push(...golds.map(() => x - left));
  }

  return columns;
}

describe('the lake, as the last Fable review found it', () => {
  it('keeps a leaping fish where it sprang beside the convoy while the camera pans', () => {
    const { game } = createChaseGame();
    const start = LAKE_LIFE.leapEvery * 20;
    const ages = Array.from({ length: LAKE_LIFE.leapTicks * 4 }, (_, age) => age);
    const leaps = ages.map((age) => {
      game.tickCount = start + age;

      return fishPlace(game, game.camera.x + age * 2);
    });

    expect(leaps[0]).not.toBeNull();
    expect(new Set(leaps).size).toBe(1);
  });
});

describe("the Tonle Sap's last art", () => {
  it('stands the tower on its own stone down to the water, not on the raft and the planks', () => {
    const { file, feetY, paintedRight } = PROP_SPRITES.poolDoor;
    const door = readPngAlpha(join(import.meta.dirname, '../../../assets/sprites/props', file));
    const deck = feetY + DECK_FACE * 2;

    for (let x = 8; x < paintedRight; x++) {
      expect(door.alpha(x, deck), `${x}`).toBe(255);
    }
  });

  it("outlines the plinth's left end, where it was cut straight through the stone", () => {
    for (const file of [PROP_SPRITES.poolDoor.file, PROP_SPRITES.poolDoorBroken.file]) {
      const door = readPngAlpha(join(import.meta.dirname, '../../../assets/sprites/props', file));
      for (let y = PROP_SPRITES.poolDoor.feetY; y < door.height; y++) {
        const end = Array.from({ length: door.width }, (_, x) => x).find((x) => door.alpha(x, y));

        expect(Math.max(...door.rgb(end, y)), `${file} ${y}`).toBeLessThan(40);
      }
    }
  });

  it("keeps the pale blue rim on the Crocodile King's scutes, which lining his mouths had greyed", () => {
    const { file, frameWidth, frameHeight } = ENEMY_SPRITES.crocKing;
    const sheet = readPngAlpha(join(import.meta.dirname, '../../../assets/sprites/enemies', file));
    let rim = 0;
    for (let x = 0; x < frameWidth; x++) {
      const column = Array.from({ length: frameHeight }, (_, y) => sheet.rgb(x, y));
      rim += column.filter(([red, , blue]) => blue - red > 100).length;
    }

    expect(rim).toBeGreaterThan(200);
  });

  it("lines the Crocodile King's open jaws in dark red, never gold, all through his rush", () => {
    for (const frame of [4, 5, 6, 7]) {
      const golds = goldColumns(frame);
      // his front wrist's band is most of his gold; his jaws reach well ahead of it
      const band = golds.reduce((sum, x) => sum + x, 0) / golds.length;
      const inJaws = golds.filter((x) => x > band + JAWS_AHEAD);

      expect(inJaws.length, `frame ${frame}`).toBeLessThan(12);
    }
  });
});
