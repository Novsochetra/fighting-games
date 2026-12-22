function drop(painter, particle) {
  const height = Math.abs(particle.vy) > 1.2 ? 2 : 1;

  painter.alpha(Math.min(1, particle.life / 10));
  painter.use(particle.color).rect(particle.x, particle.y, 1, height);
  painter.alpha(1);
}

function splinter(painter, particle) {
  const flat = particle.resting || (particle.life >> 2) & 1;
  const [width, height] = flat ? [3, 1] : [1, 3];

  painter.alpha(Math.min(1, particle.life / 12));
  painter.use(particle.color).rect(particle.x, particle.y, width, height);
  painter.alpha(1);
}

export const SEA_PARTICLE_DRAWS = { drop, splinter };
