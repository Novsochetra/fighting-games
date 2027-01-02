import { MISSIONS } from '../../src/data/missions/index.js';
import { heroesOf } from '../../src/sim/coop/heroes.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { startMove } from '../../src/sim/fighters/actions.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { spawnEnemy, spawnWaiting } from '../../src/sim/stage/spawn-enemy.js';
import { stand } from './ride-game.js';
import { createTestGame, release, runTicks } from './test-game.js';

export const phnomKulen = MISSIONS.find((one) => one.theme === 'phnomKulen');
const crown = phnomKulen.zones[phnomKulen.zones.length - 1];

export const FLOOR = 184;
export const LEDGE_UP = 48;
export const WIDE = 384;
// [from its left end, width] of the ledge at each side
export const LEDGES = [
  [18, 84],
  [282, 84],
];
const SLEEPS_AT = 262;
const LONGEST_WAIT = 2400;

export const at = (x) => crown.left + x;

function layCrown(game, { ledges }) {
  const { heights } = game.terrain;
  const platforms = LEDGES.map(([x, width]) => ({ x: at(x), y: FLOOR - LEDGE_UP, width }));
  Object.assign(game, {
    ...{ boats: [], fences: [], crates: [], props: [], pickups: [], projectiles: [] },
    terrain: {
      heights: new Int16Array(heights?.length ?? crown.right + WIDE).fill(FLOOR),
      platforms: ledges ? platforms : [],
      water: [],
    },
    arena: { left: crown.left, right: crown.left + WIDE },
  });
}

// a boss who never comes to it fails the test instead of holding it for good
export function runUntil(game, isSo, longest = LONGEST_WAIT) {
  for (let i = 0; i < longest; i++) {
    runTicks(game, 1);
    if (isSo()) {
      return i + 1;
    }
  }

  throw new Error('the Prism Hunter never came to it');
}

// he is asleep where his ship lies, or `waits` false: he is sent in from the side, as on a road with no place of his
export function meetPrismHunter({ partner = null, ledges = true, waits = true, hero } = {}) {
  const game = createTestGame({ settings: hero ? { hero } : {} });
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, phnomKulen.index);
  startPlay(game);
  const zoneIndex = phnomKulen.zones.length - 1;
  const waveIndex = crown.waves.length - 1;
  Object.assign(game.stage, { zoneIndex, waveIndex, spawnQueue: [], posted: zoneIndex });
  layCrown(game, { ledges });
  game.fighters = game.fighters.filter(({ side }) => side === 'player');
  game.camera.x = crown.left;
  game.fighters.forEach((one, i) => stand(game, one, at(90 - i * 30)));
  if (waits) {
    spawnWaiting(game, 'prismHunter', at(SLEEPS_AT));
  } else {
    spawnEnemy(game, 'prismHunter', 1);
  }

  runTicks(game, 1);

  return game;
}

export function duelWithPrismHunter(options = {}) {
  const game = meetPrismHunter(options);
  runUntil(game, () => !['hunterSleeps', 'hunterRises'].includes(game.boss.move?.id));

  return game;
}

export const heal = (game) => heroesOf(game).forEach((hero) => (hero.hp = hero.maxHp));

export const letGo = (game) =>
  ['left', 'right', 'down', 'jump', 'light'].forEach((action) => release(game, action));

function place(game, { hero, hunter, facing }) {
  const { player, boss } = game;
  stand(game, player, at(hero));
  boss.x = at(hunter);
  boss.facing = facing ?? (boss.x > player.x ? -1 : 1);
  Object.assign(player, { hitstun: 0, invincible: 0, facing: -boss.facing });
  game.projectiles = [];
  heal(game);
}

// what he has let loose outlives the move: he only stands till the last of it is gone
function isOver(game, move) {
  const { boss, projectiles } = game;
  const isOut = projectiles.some(({ kind }) => kind.startsWith('hunter'));
  if (boss.move?.id === move) {
    return false;
  }

  if (isOut && boss.move?.id !== 'hunterStands') {
    startMove(game, boss, 'hunterStands');
  }

  return !isOut;
}

// he is put where he is to stand and the move begins, for so many `ticks` or till all of it is over; tells how much
// health the hero lost
export function playMove(game, move, { ticks, hero = 120, hunter = 262, facing, steer } = {}) {
  const { player, boss } = game;
  place(game, { hero, hunter, facing });
  startMove(game, boss, move);
  const isDone = (tick) => (ticks ? tick >= ticks : isOver(game, move));
  for (let i = 0; i < LONGEST_WAIT && !isDone(i); i++) {
    steer?.(i, boss.duel);
    runTicks(game, 1);
  }

  letGo(game);

  return player.maxHp - player.hp;
}
