import { ROOF_BAT } from '../../art/hanger-colors.js';

// its wings up and its wings down, as [x, y, width, height] from its middle
const BEATS = [
  [
    [-5, -3, 2, 1],
    [3, -3, 2, 1],
    [-4, -2, 3, 1],
    [1, -2, 3, 1],
    [-1, -1, 2, 3],
  ],
  [
    [-1, -1, 2, 3],
    [-5, 0, 4, 1],
    [1, 0, 4, 1],
    [-6, 1, 2, 1],
    [4, 1, 2, 1],
  ],
];

export const ROOF_PARTICLE_DRAWS = {
  roofBat(painter, particle) {
    const x = Math.round(particle.x);
    const y = Math.round(particle.y);
    const beat = BEATS[(particle.life >> 2) & 1];

    painter.alpha(Math.min(1, particle.life / 12));
    painter.use(ROOF_BAT.edge);
    for (const [dx, dy, width] of beat) {
      painter.rect(x + dx, y + dy - 0.5, width, 0.5);
    }

    painter.use(particle.color);
    for (const [dx, dy, width, height] of beat) {
      painter.rect(x + dx, y + dy, width, height);
    }

    painter.alpha(1);
  },
};
