import { bossTurned } from '../brains/enemy/boss-kit.js';
import { spawnRaiderAt } from './spawn-enemy.js';
import { currentZone } from './mission.js';
import { groundAt } from './terrain.js';

const LEAP_VY = -5;
const LEAP_VX = 1.2;

export function updateTurnRaiders(game, zone) {
  const raiders = zone?.turnRaiders;
  if (!raiders || game.stage.turnRaidersOut || !bossTurned(game.boss)) {
    return;
  }

  game.stage.turnRaidersOut = true;

  for (const [kind, x] of raiders) {
    const raider = spawnRaiderAt(game, kind, { x, y: groundAt(game.terrain, x) });
    Object.assign(raider, {
      airborne: true,
      state: 'air',
      vy: LEAP_VY,
      vx: raider.facing * LEAP_VX,
    });
    game.io.sfx('break', false, { x });
  }
}

export function keepBossOnDeck(game, zone) {
  const bounds = zone?.bossBounds;
  const boss = game.boss;
  if (!bounds || !boss || boss.state === 'ko') {
    return;
  }

  const [from, to] = bounds;
  boss.x = Math.min(Math.max(boss.x, from), to);
}

// at the end of his deck he stops and stands, rather than walking on the spot toward a hero he
// cannot reach (Koh Rong's Chief, with the hero up on the stern castle)
export function holdAtDeckEnd(game, boss) {
  const bounds = currentZone(game)?.bossBounds;
  if (!bounds || boss.state !== 'walk') {
    return;
  }

  const [from, to] = bounds;
  const next = boss.x + boss.vx;
  const outward = (next <= from && boss.vx < 0) || (next >= to && boss.vx > 0);
  if (outward) {
    Object.assign(boss, { x: Math.min(Math.max(next, from), to), state: 'idle', vx: 0 });
  }
}
