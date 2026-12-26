import { GROUND_Y } from '../../src/config.js';
import { spawnEnemy } from '../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame, runTicks, tap } from './test-game.js';

export const raiders = (game) => game.fighters.filter((fighter) => fighter.side === 'enemy');

// three raiders spread across the screen, then the bar is filled and ULT pressed
export function startUltimate(hero) {
  const game = createPlayingGame({ settings: { hero } });
  runTicks(game, 30);
  for (const [kind, side] of [
    ['grunt', 1],
    ['scrapper', 1],
    ['knife', -1],
  ]) {
    spawnEnemy(game, kind, side);
  }

  raiders(game).forEach((raider, i) => {
    Object.assign(raider, { entering: false, x: game.player.x + [70, 140, -60][i], hp: 400 });
    raider.maxHp = 400;
    raider.ai.cooldown = 999;
  });
  game.ultMeter = 100;
  tap(game, 'ult');

  return game;
}

// watch the ultimate tick by tick until the Shade is back on its feet
export function watchUltimate(game, look) {
  const seen = { ticks: 0, kinds: new Set(), lowest: GROUND_Y, frozen: 0 };
  while (game.player.state === 'ult' && seen.ticks < 400) {
    runTicks(game, 1);
    seen.ticks++;
    seen.lowest = Math.min(seen.lowest, game.player.y);
    seen.frozen = Math.max(seen.frozen, raiders(game).filter((raider) => raider.frozen).length);
    game.summons.forEach((summon) => seen.kinds.add(summon.kind));
    look?.(game, seen);
  }

  return seen;
}

export function everyRaiderHurt(game) {
  return raiders(game).every((raider) => raider.hp < raider.maxHp);
}
