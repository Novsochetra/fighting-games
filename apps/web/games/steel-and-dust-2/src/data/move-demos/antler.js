// his first heavy stomps a wave down the road both ways, so nobody is left standing for the blows after
// it; one thrown up first is over the wave, and comes down into them
const STOMP = { raiders: [14, 38], waits: { K1: 39 } };

const HEAVIES = { ...STOMP, steps: ['UK', 'K1', 'K2', 'K3'] };

const HERD_CHARGE = { ...STOMP, steps: ['UK', 'K1', 'K2', 'S2'], raiders: [14, 38, 130] };

// the special waits for the raiders to get up, as the quake throws nobody who is in the air
const EARTHSHAKER = {
  ...STOMP,
  steps: ['UK', 'K1', 'K2', 'K3', 'S3'],
  waits: { ...STOMP.waits, S3: 34 },
};

// one within his reach, and more down the road for the stags
const HERD_ROAD = [22, 60, 110];
const DIVE_ROAD = [22, 80];
// his third light knocks down all it hits; the second raider stands just far enough to be in the air
// still as the fourth comes
const RAM_ROAD = [18, 43];

export const ANTLER_DEMOS = {
  combos: [
    {
      id: 'ram',
      name: 'Ram and ram again',
      steps: ['L1', 'L2', 'L3', 'dash', 'DA'],
      raiders: [20, 90, 130],
      tip: 'The third hit is a ram. It sends a spirit stag down the road. The dash hit sends one more.',
    },
    {
      id: 'stomp',
      name: 'Throw up, then stomp',
      steps: HEAVIES.steps,
      raiders: [...STOMP.raiders, -60, 70],
      waits: STOMP.waits,
      tip: 'Throw one up. The stomp knocks down the others, in front and behind. Then hit the one in the air.',
    },
    {
      id: 'sky',
      name: 'Down from the sky',
      steps: ['UK', 'follow', 'AL', 'AL2', 'AL3', 'AK', 'AS'],
      raiders: DIVE_ROAD,
      tip: 'Keep ↑ held and you jump after him. The last hit drops on him, and a spirit stag runs out.',
    },
    {
      id: 'herd',
      name: 'Three stags',
      steps: ['C2'],
      raiders: HERD_ROAD,
      tip: 'Hold it until the sparks turn gold, then let go. Three spirit stags run out, one after the other.',
    },
  ],
  techniques: {
    S1: {
      tip: 'He runs in and throws the raider back over his head. Small hits do not stop him.',
    },
    S2: {
      ...HERD_CHARGE,
      tip: 'The special is K K J. He runs in, and two spirit stags run on ahead. Throw one up first, or his first K knocks them all down.',
    },
    S3: {
      ...EARTHSHAKER,
      tip: 'The special is K K K J. He hits the ground, and the raiders on the road fly up. Wait a little before the J, so that they are back on their feet.',
    },
    AS: {
      raiders: DIVE_ROAD,
      tip: 'Start it high in the jump. He drops on the raider and bounces off. A spirit stag runs out ahead.',
    },
  },
  tuned: {
    light: { raiders: RAM_ROAD },
    heavy: {
      ...HEAVIES,
      tip: 'Slow and strong. The first one shakes the road and knocks raiders down. Throw one up before it, and the next two hit him.',
    },
    charge: { raiders: HERD_ROAD },
    L4: { raiders: RAM_ROAD },
    L5: { raiders: RAM_ROAD },
    K2: { ...STOMP, steps: ['UK', 'K1', 'K2'] },
    K3: HEAVIES,
    C2: { raiders: HERD_ROAD },
    DA: { raiders: [70, 115] },
    S2: HERD_CHARGE,
    S3: EARTHSHAKER,
    AS: { raiders: DIVE_ROAD },
  },
  ultimate:
    'Spirit stags run in from both sides. Then the great stag runs over every raider on the road.',
};
