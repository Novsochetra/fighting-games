const LENGTHS = [5, 8, 12];
const TURNS = 8;
const TURN_TICKS = 4;

// a sliver's pixels at each eighth of a half turn: a row lit, and under its thick end one in its shade
const SLIVERS = LENGTHS.map((length) =>
  Array.from({ length: TURNS }, (_, turn) => {
    const angle = (turn * Math.PI) / TURNS;

    return Array.from({ length }, (__, i) => [
      Math.round(Math.cos(angle) * (i - length / 2)),
      Math.round(Math.sin(angle) * (i - length / 2)),
    ]);
  }),
);

// a curl of bark: [x, y, tone] seen open to each side in turn
const CURL = [
  [1, 0, 0],
  [2, 0, 0],
  [0, 1, 0],
  [0, 2, 1],
  [1, 3, 1],
  [2, 3, 1],
  [3, 2, 1],
];

function drawSliver(painter, { x, y, size, tones }, turn) {
  const points = SLIVERS[size][turn % TURNS];
  painter.use(tones[1]);
  points
    .slice(1, Math.ceil(points.length * 0.7))
    .forEach(([dx, dy]) => painter.rect(x + dx, y + dy + 1, 1, 1));
  painter.use(tones[0]);
  points.forEach(([dx, dy]) => painter.rect(x + dx, y + dy, 1, 1));
}

function drawCurl(painter, { x, y, tones }, turn) {
  for (const [dx, dy, tone] of CURL) {
    const [across, down] = [turn & 1 ? 3 - dx : dx, turn & 2 ? 3 - dy : dy];
    painter.use(tones[tone]).rect(x + across - 2, y + down - 3, 1, 1);
  }
}

function deadwood(painter, particle) {
  if (particle.wait > 0) {
    return;
  }

  const { spin, turn, life, resting, shape } = particle;
  const at = { ...particle, x: Math.round(particle.x), y: Math.round(particle.y) - 1 };
  const turned = resting ? 0 : turn + spin * Math.floor(life / TURN_TICKS);
  const eighth = ((turned % TURNS) + TURNS) % TURNS;

  painter.alpha(Math.min(1, life / 14));
  (shape === 'curl' ? drawCurl : drawSliver)(painter, at, eighth);
  painter.alpha(1);
}

export const DEADWOOD_PARTICLE_DRAWS = { deadwood };
