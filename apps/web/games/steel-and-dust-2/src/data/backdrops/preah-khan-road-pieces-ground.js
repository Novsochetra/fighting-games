const fromLeft = (name, own) => ({ file: `road/${name}`, anchor: 'left', ...own });

const upTo = (count) => Array.from({ length: count }, (_, i) => i);

const plays = (name, count, period) =>
  fromLeft(`${name}-0`, { frames: upTo(count).map((i) => `road/${name}-${i}`), period });

const GROUND = {
  'road-way': fromLeft('painted-way'),
  'road-steps': fromLeft('painted-steps'),
  'road-old-bank': fromLeft('painted-old-bank'),
  'road-low-way': fromLeft('painted-low-way'),
  'road-cliff': fromLeft('painted-cliff'),
  'road-bridge': fromLeft('painted-bridge'),
  'road-bed': fromLeft('painted-bed'),
  // in the dry field past the bridge's broken end
  'road-palms': fromLeft('painted-tall-palms'),
  'road-fallen': fromLeft('painted-fallen'),
  'road-pier': fromLeft('painted-pier'),
  'road-bank': fromLeft('painted-bank'),
  'road-earth': fromLeft('painted-earth'),
  'road-dike': fromLeft('painted-dike'),
  'road-tunnel-roof': fromLeft('painted-tunnel-roof'),
  'road-elephant': fromLeft('painted-statue'),
  // on the lake's half of the dike: the next zone's list lays them
  'road-dike-end': fromLeft('painted-dike-end'),
};

const FIRE = {
  'road-kiln': fromLeft('painted-kiln', { sink: 1 }),
  'candle-flames': plays('painted-candle-flames', 4, 8),
  'kiln-fire': plays('painted-kiln-fire', 6, 7),
  'kiln-smoke': plays('painted-kiln-smoke', 18, 8),
};

export const ROAD_GROUND_PIECES = { ...GROUND, ...FIRE };
