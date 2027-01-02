import { startCoop } from '../../src/sim/coop/partner.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { runUntil, phnomKulen } from './prism-hunter-duel.js';
import { stand } from './ride-game.js';
import { createTestGame, runTicks } from './test-game.js';

// columns of the crown's own design from its zone's left wall, the boards' middle and their row
const LEFT = -296;
export const column = (x) => LEFT + x;
export const BEAM = { x: 713, row: 172 };
export const GROUND_OF_HIS = { left: 512, right: 896 };
export const SLEEPS_AT = 776;

const crown = phnomKulen.zones[phnomKulen.zones.length - 1];
export const onCrown = (x) => crown.left + column(x);

const raiders = ({ fighters }) => fighters.filter(({ side, def }) => side === 'enemy' && !def.boss);

export function comeToTheCrown({ partner = null } = {}) {
  const game = createTestGame({});
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, phnomKulen.index);
  startPlay(game);
  const zoneIndex = phnomKulen.zones.length - 1;
  Object.assign(game.stage, { zoneIndex, waveIndex: -1, spawnQueue: [] });
  game.camera.x = crown.left;
  game.fighters
    .filter(({ side }) => side === 'player')
    .forEach((hero, i) => stand(game, hero, onCrown(360 - i * 24)));
  runUntil(game, () => game.stage.waveIndex === 0 && game.stage.spawnQueue.length === 0);

  return game;
}

export function clearTheCrown(game) {
  raiders(game).forEach((raider) => (raider.removed = true));
  runUntil(game, () => game.boss);
}

// the screen waits for a hero at its left edge
export const walkOn = (game) =>
  game.fighters
    .filter(({ side }) => side === 'player')
    .forEach((hero, i) => stand(game, hero, onCrown(540 - i * 4)));

export function wakeOnTheCrown(options) {
  const game = comeToTheCrown(options);
  clearTheCrown(game);
  walkOn(game);
  runUntil(game, () => !game.arena.slidesTo);
  stand(game, game.player, onCrown(600));
  runUntil(game, () => !['hunterSleeps', 'hunterRises'].includes(game.boss.move?.id));
  runTicks(game, 1);

  return game;
}
