import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { fireTongues } from '../../../src/render/fx/patch-fire.js';
import { shotSurface } from '../../../src/render/fx/shot-surface.js';
import { fireEnemyShot } from '../../../src/sim/hazards/enemy-shots.js';
import { tossKnife } from '../../../src/sim/hazards/projectiles.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const FLIGHT_MOST = 120;
const EVERY = 5;

function playing(theme) {
  const game = createTestGame();
  selectMission(game, MISSIONS.find((one) => one.theme === theme).index);
  startPlay(game);

  return game;
}

function throwPot(game) {
  Object.assign(game.player, { invincible: FLIGHT_MOST * 2 });
  const bomber = { ...game.player, x: game.player.x - 60, facing: 1, scale: 1, side: 'enemy' };
  fireEnemyShot(game, bomber, 'bomb');

  return game.projectiles.at(-1);
}

function fireOf(game) {
  const isFire = ({ kind }) => kind === 'fire';
  for (let i = 0; i < FLIGHT_MOST && !game.projectiles.some(isFire); i++) {
    runTicks(game, 1);
  }

  return game.projectiles.find(isFire);
}

function* landings({ terrain }, { zones }) {
  for (const zone of zones) {
    for (let x = zone.left; x < zone.right; x += EVERY) {
      const decks = terrain.platforms.filter((deck) => x >= deck.x && x <= deck.x + deck.width);
      const rows = [-Infinity, ...decks.map((deck) => deck.y + 1)];
      yield* rows.map((from) => ({ x, y: floorBelow(terrain, x, from) }));
    }
  }
}

describe.each(['phnomDa', 'samborPreiKuk', 'bengMealea', 'neakPean'])(
  'a fire pot thrown in %s',
  (theme) => {
    it('wears the look of its road in the air and burning', () => {
      const game = playing(theme);

      expect(throwPot(game).look).toBe('pk');
      expect(fireOf(game).look).toBe('pk');
    });

    it('shows its flames wherever it breaks', () => {
      const game = playing(theme);
      const mission = MISSIONS.find((one) => one.theme === theme);
      const surfaceAt = shotSurface(game.terrain);
      const unseen = [...landings(game, mission)].filter(
        ({ x, y }) => fireTongues({ x, y, time: 40 }, surfaceAt).length === 0,
      );

      expect(unseen).toEqual([]);
    });
  },
);

describe('a fire pot thrown on a road with no look of its own', () => {
  it('stays the old one', () => {
    expect(throwPot(playing('banteaySrei'))).not.toHaveProperty('look');
  });
});

describe("a raider's thrown knife", () => {
  const thrown = (theme) => {
    const game = playing(theme);
    tossKnife(game, { ...game.player, x: game.player.x - 60, facing: 1, scale: 1, side: 'enemy' });

    return game.projectiles.at(-1);
  };

  it('is the painted one on the road that has it, and flies as every knife does', () => {
    const { look, ...painted } = thrown('neakPean');
    const plain = thrown('banteaySrei');

    expect(look).toBe('npKnife');
    expect(plain).not.toHaveProperty('look');
    expect(painted).toMatchObject({ speed: plain.speed, damage: plain.damage });
  });
});
