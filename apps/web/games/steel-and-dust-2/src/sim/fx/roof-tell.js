import { ROOF_BAT } from '../../art/hanger-colors.js';
import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { missionOf } from '../stage/mission.js';
import { fxBetween } from './fx-random.js';
import { trickleGrit } from './grit-fx.js';
import { addDust } from './particles.js';

const BAT_LIFE = 40;

export function roofTell(game, { x, y, direction }) {
  const { debris, ground } = PAINTED_THEMES[missionOf(game).theme];
  const colors = debris ?? [ground.sand];

  trickleGrit(game, { x, y, colors });
  trickleGrit(game, { x, y, colors });
  addDust(game, { x, y: y + 5, count: 4, color: ground.sand });
  game.particles.push({
    kind: 'roofBat',
    x,
    y: y + 6,
    vx: direction * fxBetween(game, 1.4, 2),
    vy: fxBetween(game, 0.5, 0.9),
    life: BAT_LIFE,
    maxLife: BAT_LIFE,
    color: ROOF_BAT.wing,
  });
  game.io.sfx('gritTrickle', false, { x });
}

export const ROOF_PARTICLE_MOVERS = {
  // it drops off the rock, levels out and climbs away
  roofBat(particle) {
    particle.x += particle.vx;
    particle.y += particle.vy;
    particle.vy -= 0.05;
  },
};
