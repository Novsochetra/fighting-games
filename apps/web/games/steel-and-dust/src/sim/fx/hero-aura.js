import { randomBetween } from '../../lib/math.js';
import { themeOf } from '../fighters/hero-colors.js';
import { heroesOf } from '../coop/heroes.js';

const QUIET_STATES = new Set(['ko', 'down', 'ult']);

function shedAura(game, player) {
  const { aura } = themeOf(game, player);
  if (game.mode !== 'play' || QUIET_STATES.has(player.state) || game.tickCount % aura.every) {
    return;
  }

  game.particles.push({
    kind: 'mote',
    x: player.x + randomBetween(-8, 8),
    y: player.y - randomBetween(4, 28),
    vx: randomBetween(-0.25, 0.25),
    vy: -randomBetween(0.15, 0.55),
    life: 28,
    maxLife: 28,
    color: aura.color,
  });
}

// each Shade sheds motes of its own glow; the Firefly Shade trails a whole swarm
export function shedHeroAura(game) {
  for (const hero of heroesOf(game)) {
    if (!hero.away) {
      shedAura(game, hero);
    }
  }
}
