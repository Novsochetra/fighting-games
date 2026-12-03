import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';
import { drawInDoorway, drawWallOverHero } from '../../../src/render/fighters/doorway.js';
import { drawSurfacing } from '../../../src/render/fighters/surfacing.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { screenEdges } from '../../../src/sim/fighters/arena-bounds.js';
import { followFloor } from '../../../src/sim/fighters/terrain-motion.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { stageClear } from '../../../src/sim/stage/stage-clear.js';
import { SURFACE_TICKS } from '../../../src/sim/stage/surfacing.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const TONLE_SAP = MISSIONS.length - 1;
const FAR = 2000;
const JAWS_AHEAD = 24;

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

function goingIn() {
  const game = inThePool();
  stageClear(game);
  while (game.gateRun?.phase !== 'enter') {
    runTicks(game, 1);
  }

  return game;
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

  it('draws him coming up from below the deck, nothing of him under its edge', () => {
    const { painter, calls, draw } = recordingPainter();
    const boss = { x: 300, y: 184, surfacing: SURFACE_TICKS / 2 };

    drawSurfacing(painter, boss, draw);

    const [, , bottom] = calls.find(([name]) => name === 'rect');
    const [, , drop] = calls.find(([name]) => name === 'translate');
    expect(drop).toBeGreaterThan(0);
    expect(bottom).toBeLessThan(boss.y + 4);
  });
});

// the column of every gold pixel in a frame of his jaws rush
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

describe("the Tonle Sap's last art", () => {
  it('stands the tower on its own stone down to the water, not on the raft and the planks', () => {
    const { file, feetY, paintedRight } = PROP_SPRITES.poolDoor;
    const door = readPngAlpha(join(import.meta.dirname, '../../../assets/sprites/props', file));
    // the road's deck shows 8 screen pixels down to the water below a fighter's feet
    const deck = feetY + 16;

    for (let x = 8; x < paintedRight; x++) {
      expect(door.alpha(x, deck), `${x}`).toBe(255);
    }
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
