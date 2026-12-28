// his heavies clear the road ahead, so nobody stands near enough for the special after them; a raider
// swept off his feet first lies under the heavies and gets up right into it
const AFTER_SWEEP = { K1: 36 };

const NUNCHAKU_STORM = {
  steps: ['DL', 'K1', 'K2', 'S2'],
  raiders: [14, 39, 80],
  waits: AFTER_SWEEP,
};

const RISING_CLAW = {
  steps: ['DL', 'K1', 'K2', 'K3', 'S3'],
  raiders: [20, 40],
  waits: AFTER_SWEEP,
};

const BOTH_SIDES = [-24, 24];

export const BLUETIGER_DEMOS = {
  combos: [
    {
      id: 'comet',
      name: 'Up to Comet Kick',
      steps: ['L1', 'L2', 'L3', 'L4', 'L5', 'follow', 'AL', 'AL2', 'AL3', 'AK', 'AS'],
      raiders: [22, 50],
      waits: { AL: 10 },
      tip: 'The fifth hit throws him up. Keep ↑ held and you jump after him. The last kick has blue fire on it.',
    },
    {
      id: 'long',
      name: 'Long Chain, Chain Shot',
      steps: ['L1', 'L2', 'L3', 'L4', 'C1'],
      raiders: [16, 34, 80],
      waits: { C1: 24 },
      tip: 'The fourth hit lets the chain out. Then hold K for a moment and let go. It hits the raider far away.',
    },
    {
      id: 'lift',
      name: 'Up together',
      steps: ['UL', 'AL', 'AL2', 'AL3'],
      tip: 'The first hit takes you up with the raider. Three quick kicks keep him there.',
    },
    {
      id: 'wheel',
      name: 'Great Wheel',
      steps: ['C2'],
      raiders: BOTH_SIDES,
      tip: 'Hold it to the end, then let go. The chain turns like a wheel and hits in front and behind.',
    },
  ],
  techniques: {
    S1: {
      raiders: [22, 60],
      tip: 'One long kick with blue fire. It hits many times and carries you down the road.',
    },
    S2: {
      ...NUNCHAKU_STORM,
      tip: 'The special is K K J. The chain goes round him and hits in front and behind. The sweep comes first, so a raider gets up behind him.',
    },
    S3: {
      ...RISING_CLAW,
      tip: 'The special is K K K J. It hits a raider who is very near. The sweep comes first, so one gets up right there.',
    },
    AS: { tip: 'Start it high in the jump. He flies down on the raider and bounces off.' },
  },
  tuned: {
    charge: { raiders: BOTH_SIDES },
    C2: { raiders: BOTH_SIDES },
    C1: { raiders: [50] },
    L4: { raiders: [16, 34, 60] },
    S1: { raiders: [22, 60] },
    S2: NUNCHAKU_STORM,
    S3: RISING_CLAW,
  },
  ultimate:
    'It hits every raider on the screen. First the chain flies out and back. A storm of blue fire ends it.',
};
