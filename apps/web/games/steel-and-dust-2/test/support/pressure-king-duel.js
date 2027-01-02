import { ARENA_LEDGES } from '../../src/data/backdrops/tonle-sap-pool-places.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { heroesOf } from '../../src/sim/coop/heroes.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { startMove } from '../../src/sim/fighters/actions.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../src/sim/stage/spawn-enemy.js';
import { stand } from './ride-game.js';
import { createTestGame, release, runTicks } from './test-game.js';

export const tonleSap = MISSIONS.find((one) => one.theme === 'tonleSap');
const dock = tonleSap.zones[tonleSap.zones.length - 1];

export const FLOOR = 176;
export const LEDGE_UP = 50;
// the dock's first column in the pool's painting
const DOCK = 576;
export const WIDE = 384;
const LEDGES = ARENA_LEDGES.map(({ plate: [x, width] }) => [x - DOCK, width]);
const LONGEST_WAIT = 2000;

// a dock one screen wide, level, with a ledge at either end, and nothing on it but the two of them
function layDock(game, { ledges }) {
  const { heights } = game.terrain;
  const platforms = LEDGES.map(([x, width]) => ({ x: dock.left + x, y: FLOOR - LEDGE_UP, width }));
  Object.assign(game, {
    ...{ boats: [], fences: [], crates: [], props: [], pickups: [], projectiles: [] },
    terrain: {
      heights: new Int16Array(heights?.length ?? dock.right + WIDE).fill(FLOOR),
      platforms: ledges ? platforms : [],
      water: [],
    },
    arena: { left: dock.left, right: dock.left + WIDE },
  });
}

export const at = (x) => dock.left + x;

// a boss who never comes to it fails the test instead of holding it for good
export function runUntil(game, isSo, longest = LONGEST_WAIT) {
  for (let i = 0; i < longest; i++) {
    runTicks(game, 1);
    if (isSo()) {
      return i + 1;
    }
  }

  throw new Error('the Pressure King never came to it');
}

export function meetPressureKing({ partner = null, ledges = true, hero } = {}) {
  const game = createTestGame({ settings: hero ? { hero } : {} });
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, tonleSap.index);
  startPlay(game);
  Object.assign(game.stage, { zoneIndex: tonleSap.zones.length - 1, waveIndex: 0, spawnQueue: [] });
  layDock(game, { ledges });
  game.fighters = game.fighters.filter(({ side }) => side === 'player');
  game.camera.x = dock.left;
  game.fighters.forEach((one, i) => stand(game, one, at(120 + i * 30)));
  spawnEnemy(game, 'pressureKing', 1);
  runTicks(game, 1);

  return game;
}

export function duelWithPressureKing(options = {}) {
  const game = meetPressureKing(options);
  runUntil(game, () => game.boss.duel && game.boss.move?.id !== 'kingWake');

  return game;
}

export const heal = (game) => heroesOf(game).forEach((hero) => (hero.hp = hero.maxHp));

export const letGo = (game) =>
  ['left', 'right', 'jump', 'light'].forEach((action) => release(game, action));

// what he has let loose outlives the move: he waits till the last of it is gone
function isOver(game, move) {
  const { boss, projectiles } = game;
  if (boss.move?.id === move) {
    return false;
  }

  const isOut = projectiles.some(({ kind }) => kind.startsWith('king'));
  if (isOut && boss.move?.id !== 'kingWait') {
    startMove(game, boss, 'kingWait');
  }

  return !isOut;
}

function place(game, { hero, king, facing }) {
  const { player, boss } = game;
  stand(game, player, at(hero));
  Object.assign(player, { hitstun: 0, invincible: 0, facing: boss.x > player.x ? 1 : -1 });
  boss.x = at(king);
  boss.facing = facing ?? (boss.x > player.x ? -1 : 1);
  game.projectiles = [];
  heal(game);
}

// he is put where he is to stand, and the move begins, for so many `ticks` or till all of it is over; the health the
// hero lost comes back
export function playMove(game, move, { ticks, hero = 120, king = 292, facing, steer = () => {} }) {
  const { player, boss } = game;
  place(game, { hero, king, facing });
  startMove(game, boss, move);
  const isDone = (tick) => (ticks ? tick >= ticks : isOver(game, move));
  for (let i = 0; i < LONGEST_WAIT && !isDone(i); i++) {
    steer(i, boss.duel);
    runTicks(game, 1);
  }

  letGo(game);

  return player.maxHp - player.hp;
}
