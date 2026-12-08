import { COLORS } from '../../art/colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { randomBetween } from '../../lib/math.js';
import { missionOf } from '../stage/mission.js';

// the wrecked tanks by the road still smoke from their engine deck
export function tankSmoke(game) {
  if (game.tickCount % 7 !== 0) {
    return;
  }

  const middle = game.camera.x + VIEW_WIDTH / 2;
  for (const prop of missionOf(game).props) {
    if (prop.kind === 'tank' && Math.abs(prop.x + 30 - middle) < VIEW_WIDTH) {
      puffSmoke(game, { x: prop.x + 30, y: prop.y - 38 });
    }
  }
}

function puffSmoke(game, { x, y }) {
  game.particles.push({
    kind: 'dust',
    x: x + randomBetween(-2, 2),
    y,
    vx: randomBetween(-0.5, -0.1),
    vy: -randomBetween(0.3, 0.6),
    life: 60,
    maxLife: 60,
    size: 2,
    color: COLORS.smoke,
  });
}
