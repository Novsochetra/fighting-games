import { describe, expect, it } from 'vitest';
import { COLORS } from '../../../../src/art/colors.js';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { ENEMY_MOVES } from '../../../../src/data/enemies/enemy-moves.js';
import { drawSpriteEnemy } from '../../../../src/render/fighters/enemy-fighter.js';
import { createTintCache } from '../../../../src/render/fighters/tint.js';
import { spawnEnemy } from '../../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../../support/test-game.js';

function colouredCanvas(width, height) {
  const canvas = { width, height, color: null };
  const context = {
    clearRect: () => {},
    drawImage: () => {},
    fillRect: () => (canvas.color = context.fillStyle),
  };

  return Object.assign(canvas, { getContext: () => context });
}

function recorder() {
  const drawn = [];
  const context = {
    globalAlpha: 1,
    save: () => {},
    restore: () => {},
    translate: () => {},
    scale: () => {},
    drawImage: ({ color }) => drawn.push({ color, alpha: context.globalAlpha }),
  };
  const painter = {
    context,
    use: () => painter,
    rect: () => painter,

    alpha: (value) => {
      context.globalAlpha = value;

      return painter;
    },
  };

  return { painter, drawn };
}

// every drawing of the boss's sheet on one frame: the colour it was dyed, null for his own
function drawnWhen(struck) {
  const game = createPlayingGame();
  spawnEnemy(game, 'yeak', 1);
  const fighter = game.fighters.at(-1);
  Object.assign(fighter, { x: 200, y: 152, flashTime: 0, armorFlash: 0, ...struck });

  const { painter, drawn } = recorder();
  const images = { [fighter.def.sprite]: { color: null } };
  const sheets = { images, tints: createTintCache(colouredCanvas) };
  drawSpriteEnemy(painter, { sheets, fighter, shakeX: 0, tickCount: 2, floor: 152 });

  return drawn;
}

describe('a blow on a giant', () => {
  it('edges him in gold where his armour takes it, his own colours left as they are', () => {
    const edge = { color: COLORS.gold, alpha: 1 };

    expect(drawnWhen({ armorFlash: 4 })).toEqual([edge, edge, edge, { color: null, alpha: 1 }]);
  });

  it('is a thin flash of white over him where it hurts', () => {
    const [body, flash] = drawnWhen({ flashTime: 4 });

    expect(body).toEqual({ color: null, alpha: 1 });
    expect(flash.color).toBe(COLORS.white);
    expect(flash.alpha).toBeLessThan(0.5);
  });

  it('is told by a red edge in the last of his wind-up, never by a wash over all of him', () => {
    const move = ENEMY_MOVES.clubSlam;
    const windingUp = { state: 'attack', move, moveTime: move.startup - 4 };
    const colours = drawnWhen(windingUp).map(({ color }) => color);

    expect(colours).toEqual([...Array(3).fill(FX_COLORS.telegraph), null]);
  });
});
