import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';
import { buildTerrain, useTerrain } from '../../support/terrain-game.js';

// Bug: the Meltdown's flame lances did not seem to come from the Furnace Knight's chest. Each lance
// took its height from the ground under its tip, so over the Iron Works' rising road it flew higher
// than the furnace it left (now, his chest standing over a hero's head, it dives from it to run
// level at a hero's waist); and the flame in the furnace's mouth on the firing frame was cut off
// square where the drawn beam had been trimmed away. And his Slag Pot appeared high above his head,
// where his hands are a frame earlier, while the throwing frame thrusts his fist forward. Later the
// flame still looked cut off: its white-hot core ran right out to its front edge, with no tip of
// orange and red burning out ahead of it, and it ended in a stub as tall as the core
const originalRandom = Math.random;
const GAME = new URL('../../../', import.meta.url);
const TIP = 4;

function firingFrameFlame() {
  const { file, frameWidth, frameHeight, strips } = ENEMY_SPRITES.furnace;
  const sheet = readPngAlpha(new URL(`assets/sprites/enemies/${file}`, GAME));
  const top = strips.meltdown.row * frameHeight;
  const left = 4 * frameWidth;
  const columns = [];
  for (let x = 0; x < frameWidth; x++) {
    const column = { burning: 0, whiteHot: 0 };
    for (let y = 0; y < frameHeight; y++) {
      const [red, green] = sheet.rgb(left + x, top + y);
      const redHot = sheet.alpha(left + x, top + y) > 0 && red > 200;
      column.burning += redHot && green > 100 ? 1 : 0;
      column.whiteHot += redHot && red > 240 && green > 200 ? 1 : 0;
    }

    columns.push(column);
  }

  return columns.slice(0, columns.findLastIndex(({ burning }) => burning > 0) + 1);
}

describe('the Furnace Knight’s effects', () => {
  beforeEach(() => {
    Math.random = seededRandom(8);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('fire the flame lances out of his chest, then level at a hero’s waist over a road that rises', () => {
    const terrain = buildTerrain({
      ground: [
        [0, 0],
        [120, 6],
        [240, 6],
        [300, 0],
      ],
    });
    const game = useTerrain(createPlayingGame(), terrain);
    game.arena = { left: 0, right: 384 };
    game.player.x = 40;
    game.player.y = groundAt(terrain, 40);
    game.player.invincible = 9999;
    spawnEnemy(game, 'furnace', 1);
    const knight = game.boss;
    Object.assign(knight, { entering: false, x: 340, y: groundAt(terrain, 340), facing: -1 });
    knight.ai.cooldown = 9999;
    startMove(game, knight, 'meltdown');
    runTicks(game, 73);
    const lance = game.projectiles.find((shot) => shot.kind === 'flameLance');
    expect(knight.y - lance.mouth.y).toBeCloseTo(19 * knight.scale, 5);
    const levelHeights = new Set();
    while (game.projectiles.includes(lance) && lance.x > 60) {
      runTicks(game, 1);
      knight.ai.cooldown = 9999;
      if (lance.x < lance.bend.x) {
        levelHeights.add(lance.y);
      }
    }

    expect([...levelHeights]).toEqual([knight.y - 14]);
  });

  it('throw the Slag Pot from his fist as his arm thrusts forward, not above his head', () => {
    const game = createPlayingGame();
    game.arena = { left: 0, right: 384 };
    game.player.x = 100;
    spawnEnemy(game, 'furnace', 1);
    const knight = game.boss;
    Object.assign(knight, { entering: false, x: 260, facing: -1 });
    knight.ai.cooldown = 9999;
    startMove(game, knight, 'slagPot');
    runTicks(game, knight.move.startup + 1);
    const pot = game.projectiles.find((shot) => shot.kind === 'slagPot');
    const fist = { ahead: 36 / 2, up: 52 / 2 };
    expect(knight.x - pot.x).toBeCloseTo(fist.ahead * knight.scale + pot.speed, 0);
    expect(Math.abs(knight.y - fist.up * knight.scale - pot.y)).toBeLessThan(6);
  });

  it('leave the firing frame a flame that ends in a point, not cut off square', () => {
    const flame = firingFrameFlame();
    expect(flame.at(-1).burning).toBeLessThanOrEqual(3);
    expect(flame.at(-2).burning).toBeLessThanOrEqual(3);
  });

  it('burn the firing frame’s flame out to a tip of orange and red ahead of its white-hot core', () => {
    const tip = firingFrameFlame().slice(-TIP);
    expect(tip.map(({ whiteHot }) => whiteHot)).toEqual([0, 0, 0, 0]);
    for (let i = 1; i < TIP; i++) {
      expect(tip[i].burning).toBeLessThanOrEqual(tip[i - 1].burning);
    }
  });
});
