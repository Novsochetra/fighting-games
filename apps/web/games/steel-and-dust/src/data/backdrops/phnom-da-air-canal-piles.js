// what holds the landings up is hidden from the flood's front down: it is carried on over that to where it
// stands in the water, with what is tied up under the boards (`pd_zone_canal_piles.py`)
const TOP = 196;
const LANDINGS = [
  { name: 'near', x: 49, period: 15 },
  { name: 'far', x: 1160, period: 17 },
];

const beats = (name) => [0, 1, 2, 3].map((frame) => `canal-piles-${name}-${frame}`);

export const CANAL_PILES = {
  kind: 'loops',
  plane: 'front',
  loops: LANDINGS.map(({ name, ...place }) => ({ frames: beats(name), y: TOP, ...place })),
};

export const PILE_SPRITES = LANDINGS.flatMap(({ name }) => beats(name));
