const ROAD = 184;

// the day through a gap: a leaning shaft whose foot lies at `x` on the floor `rise` over the road, and
// the pool it makes there, `pool` of its own light. Its picture leans right as it falls, by about half
// its width
export const shaft = (zone, { x, rise = 0, alpha = 0.6, pulse = 420, width = 100, pool = 0.8 }) => [
  { name: `shaft-${zone}`, x: x - width / 4, y: ROAD - rise - 172, alpha, pulse },
  { name: `pool-${zone}`, x, y: ROAD - rise - 6, alpha: alpha * pool, pulse },
];

export const lights = (plane, list) => ({ kind: 'lightSprites', plane, lights: list });
