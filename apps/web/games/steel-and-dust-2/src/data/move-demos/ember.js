// the last one stands past the blade, to show how far the flames run
const FIRE_ROAD = [22, 40, 80];
const WALL_ROAD = [16, 40, 84];
const MOON_ROAD = [24, 60, 100];
const NEAR_AND_FAR = [22, 50];
// the nearer one in front, as auto-aim turns him to whoever is nearest
const BOTH_SIDES = [22, -28];

export const EMBER_DEMOS = {
  combos: [
    {
      id: 'sky',
      name: 'Flames to the sky',
      steps: ['L1', 'L2', 'L3', 'L4', 'L5', 'follow', 'AL', 'AL2', 'AL3', 'AK', 'AS'],
      raiders: [16, 34],
      tip: 'The fourth cut raises two flame pillars. The fifth throws the raiders up. Keep ↑ held and you jump after them. Then he dives down with fire.',
    },
    {
      id: 'wildfire',
      name: 'Burn them all',
      steps: ['K1', 'K2', 'K3'],
      raiders: FIRE_ROAD,
      tip: 'Every heavy cut sets raiders burning. The fire goes on hurting them. The third cut raises three flame pillars ahead.',
    },
    {
      id: 'ring',
      name: 'Plunge into fire',
      steps: ['UK', 'follow', 'ADK'],
      raiders: [22, 50, -28],
      waits: { ADK: 12 },
      tip: 'Throw one up, keep ↑ held and jump after him. Then dive on him: flames come up in front and behind.',
    },
    {
      id: 'moon',
      name: 'Moon and four flames',
      steps: ['C2'],
      raiders: MOON_ROAD,
      tip: 'Hold it until the sparks turn gold, then let go. Four flame pillars run down the road.',
    },
  ],
  techniques: {
    S1: {
      raiders: NEAR_AND_FAR,
      tip: 'A long, low cut. It hits under a shield, and the raiders burn for a long time.',
    },
    S2: {
      raiders: WALL_ROAD,
      tip: 'Three flame pillars come up ahead. They hit a raider the sword cannot reach.',
    },
    S3: {
      raiders: [16, 40],
      tip: 'Use it on a raider who is near. It throws him high up, and he burns.',
    },
    AS: {
      raiders: NEAR_AND_FAR,
      tip: 'Start it high in the jump. He dives on the raider and bounces off. Two flame pillars come up ahead.',
    },
  },
  tuned: {
    heavy: {
      raiders: FIRE_ROAD,
      tip: 'Slow and strong. They set raiders burning. Each one uses a little of your ULT bar.',
    },
    charge: { raiders: MOON_ROAD },
    dive: {
      raiders: BOTH_SIDES,
      tip: 'Drops you straight down on him. Flames come up in front and behind.',
    },
    K3: { raiders: FIRE_ROAD },
    C2: { raiders: MOON_ROAD },
    ADK: { raiders: BOTH_SIDES },
    S1: { raiders: NEAR_AND_FAR },
    S2: { raiders: WALL_ROAD },
    AS: { raiders: NEAR_AND_FAR },
  },
  ultimate:
    'It hits every raider on the screen. Flames run out both ways. Then a phoenix flies over them and ends in a big blast of fire.',
};
