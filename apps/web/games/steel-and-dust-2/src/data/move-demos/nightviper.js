const BOTH_SIDES = [18, 42, -14];

const VIOLET_RISE = {
  steps: ['DL', 'K1', 'K2', 'K3', 'S3'],
  raiders: [12, 32],
  waits: { S3: 20 },
};

export const NIGHTVIPER_DEMOS = {
  combos: [
    {
      id: 'fang',
      name: 'Climb and Fang Drop',
      steps: ['L1', 'L2', 'L3', 'L4', 'L5', 'follow', 'AL', 'AL2', 'AL3', 'AK', 'AS'],
      raiders: [16, 34],
      tip: 'The fifth hit throws him up. Keep ↑ held and she jumps after him. Then she drops on both raiders.',
    },
    {
      id: 'sides',
      name: 'Front and back',
      steps: ['L1', 'L2', 'L3', 'LLK'],
      raiders: [22, -14],
      tip: 'The third hit is a spin. It cuts the raider behind her too. The heavy throws the one in front up.',
    },
    {
      id: 'arrow',
      name: 'Dash and arrow',
      steps: ['dash', 'DA', 'K1', 'S1'],
      raiders: [64, 90],
      tip: 'The dash cut throws the first raider away. The next one takes one heavy and four fast cuts.',
    },
    {
      id: 'moon',
      name: 'Violet Moon',
      steps: ['C2'],
      raiders: [22, 80, 130],
      tip: 'Hold it until the sparks turn gold, then let go. A wave flies out and hits the raiders far away.',
    },
  ],
  techniques: {
    S1: {
      tip: 'She rushes in behind both swords and cuts four times. The last cut throws him down.',
    },
    S2: {
      raiders: BOTH_SIDES,
      tip: 'She turns with both swords out. They cut in front of her and behind her.',
    },
    S3: {
      ...VIOLET_RISE,
      tip: 'The special is K K K J. The sweep comes first, so a raider lies near her. He gets up, and she spins up and takes him with her.',
    },
    AS: { tip: 'Start it high in the jump. She drops down and forward, with both blades first.' },
  },
  tuned: { S2: { raiders: BOTH_SIDES }, S3: VIOLET_RISE },
  ultimate: 'Use it when raiders stand all round her. She cuts every one of them, near and far.',
};
