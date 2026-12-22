// a lump's [width, height] in each quarter of its turn, by its size
const SHAPES = {
  1: [
    [2, 2],
    [2, 2],
    [2, 2],
    [2, 2],
  ],
  2: [
    [4, 2],
    [3, 3],
    [2, 4],
    [3, 3],
  ],
  3: [
    [6, 3],
    [5, 4],
    [3, 6],
    [4, 5],
  ],
};
const TURN_TICKS = 5;

function lump(painter, particle) {
  const { tones, size, resting, turn, life } = particle;
  const [light, body, dark] = tones;
  const quarter = resting ? 0 : (turn + Math.floor(life / TURN_TICKS)) % 4;
  const [width, height] = SHAPES[size][quarter];
  const left = particle.x - width / 2;
  const top = particle.y - height;

  painter.alpha(Math.min(1, life / 14));
  painter.use(body).rect(left, top, width, height);
  painter.use(dark).rect(left, top + height - 1, width, 1);
  painter.use(light).rect(left, top, Math.max(1, width - 1), 1);
  painter.alpha(1);
}

export const RUBBLE_PARTICLE_DRAWS = { lump };
