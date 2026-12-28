import { BOKATOR_HEAVY_ART as ART } from '../../../art/heavy-fx/bokator.js';
import { point } from '../../painter.js';

// the tail is where the mote was a tick and a half ago on its spiral
function bokatorBreath(painter, particle) {
  const angle = particle.angle - particle.spin * 1.5;
  const radius = particle.radius + particle.shrink * 1.5;
  const tail = point(
    particle.cx + Math.cos(angle) * radius,
    particle.cy + Math.sin(angle) * radius * 0.7,
  );
  painter.use(ART.breathTail).line(tail, point(particle.x, particle.y), 1);
  painter.use(particle.color).rect(particle.x, particle.y, 1, 1);
}

function bokatorDust(painter, particle) {
  const share = particle.life / particle.maxLife;
  const height = particle.size > 2 ? 2 : 1;
  painter.alpha(share > 0.5 ? 0.85 : 0.45);
  painter
    .use(share > 0.6 ? ART.dustLight : ART.dust)
    .rect(particle.x - particle.size / 2, particle.y - height, particle.size + 1, height);
  painter.alpha(1);
}

// flat to the light it shines as a fleck, edge-on it is a dark speck
function bokatorLeaf(painter, particle) {
  const flat = ((particle.life + particle.phase) >> 1) & 1;
  painter.alpha(particle.life > 4 ? 1 : 0.5);
  if (flat) {
    painter.use(particle.color).rect(particle.x, particle.y, 2, 1);
  } else {
    painter.use(ART.leafEdge).rect(particle.x, particle.y, 1, 1);
  }

  painter.alpha(1);
}

export const BOKATOR_PARTICLE_DRAWS = {
  bokatorBreath,
  bokatorDust,
  bokatorLeaf,
};
