import { MISSIONS } from '../../src/data/missions/index.js';
import { knockOut } from '../../src/sim/combat/knock-out.js';
import { heroesOf } from '../../src/sim/coop/heroes.js';
import { resetRun } from '../../src/sim/reset-run.js';
import { createCoopGame } from './coop-game.js';
import { routeGame, startAt } from './route-walker.js';
import { runTicks } from './test-game.js';

export const NEAK_PEAN = MISSIONS.find((mission) => mission.theme === 'neakPean');
export const GALLOP = NEAK_PEAN.zones.findIndex((zone) => zone.gallop);

// a road with its hero on the deck of Balaha's raft, still at the jetty
export function createGallopGame() {
  const { game } = routeGame('neakPean', GALLOP);
  const { lake } = game.gallop;
  startAt(game, lake.from - 10);
  Object.assign(game.player, { x: lake.from + 30, y: 184, airborne: false });

  return game;
}

export function gallopParts({ mode = 'pulling', run = {}, horse = {}, raft = {} } = {}) {
  const { gallop } = createGallopGame();
  Object.assign(gallop.horse, { mode, ...horse });
  Object.assign(gallop.run, run);

  return { gallop, raft: { x: gallop.lake.from, y: 184, width: 192, kind: 'npRaft', ...raft } };
}

export function twoAboard() {
  const game = createCoopGame();
  resetRun(game, NEAK_PEAN.index);
  Object.assign(game, { mode: 'play', crates: [], gateRun: null });
  game.stage.zoneIndex = GALLOP;
  const { lake } = game.gallop;
  heroesOf(game).forEach((hero, i) => {
    Object.assign(hero, { x: lake.from + 40 + i * 50, y: 184, airborne: false, state: 'idle' });
  });

  game.camera.x = lake.from - 100;

  return game;
}

export const raidersIn = (game) =>
  game.fighters.filter(({ side, state }) => side === 'enemy' && state !== 'ko');

// stands in for the players' fighting, so a crossing plays out with nobody at the keys
function fightOn(game, ages, stands) {
  heroesOf(game).forEach((hero) => {
    hero.hp = hero.maxHp;
  });

  for (const raider of raidersIn(game)) {
    ages.set(raider, (ages.get(raider) ?? 0) + 1);
    if (ages.get(raider) > stands) {
      raider.hp = 0;
      knockOut(game, raider, 1);
    }
  }
}

export function crossLake(game, watch, { stands = 200, most = 60 * 90 } = {}) {
  const [raft] = game.boats;
  const ages = new Map();
  let ticks = 0;
  while (raft.x < raft.mooring && ticks < most) {
    game.tickCount++;
    runTicks(game, 1);
    fightOn(game, ages, stands);
    ticks++;
    watch(game, raft, ticks);
  }

  return ticks;
}
