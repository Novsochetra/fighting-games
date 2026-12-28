const NEAR_AND_FAR = [22, 50];
const IN_A_LINE = [20, 40, 60];
const SIDE_BY_SIDE = [22, 40];

export const BLUE_DEMOS = {
  combos: [
    {
      id: 'sky',
      name: 'Out of the ice',
      steps: ['L1', 'L2', 'L3', 'L4', 'L5', 'follow', 'AL', 'AL2', 'AL3', 'AK'],
      raiders: NEAR_AND_FAR,
      waits: { AL: 28 },
      tip: 'The fourth cut freezes them. Keep ↑ held and you jump. The ice breaks and throws them up to you.',
    },
    {
      id: 'air',
      name: 'Ice in the air',
      steps: ['UK', 'follow', 'AL', 'AK', 'AS'],
      tip: 'Throw him up and go after him. K freezes him in the air, and he hangs there until the ice breaks.',
    },
    {
      id: 'hold',
      name: 'Long ice',
      steps: ['K1', 'S1', 'K1', 'S1'],
      raiders: SIDE_BY_SIDE,
      tip: 'Each cut makes the ice last longer. They cannot move, and you cut them four times.',
    },
    {
      id: 'rush',
      name: 'Iai Rush',
      steps: ['C1'],
      raiders: IN_A_LINE,
      tip: 'Hold it a little, then let go. One fast cut freezes the whole line. Then all the ice breaks.',
    },
  ],
  techniques: {
    S1: {
      raiders: NEAR_AND_FAR,
      tip: 'K freezes them. This long cut hits them in the ice, and the ice lasts longer.',
    },
    S2: {
      raiders: SIDE_BY_SIDE,
      tip: 'He spins and cuts three times. The first cut freezes, the next ones hit the ice.',
    },
    S3: {
      raiders: NEAR_AND_FAR,
      tip: 'The third K freezes a raider. The thrust breaks his ice at once, and that hurts him more.',
    },
    AS: { tip: 'Start it high in the jump. He cuts down and freezes the raider below.' },
  },
  tuned: { S3: { raiders: NEAR_AND_FAR } },
  ultimate:
    'Time stops. He cuts and freezes every raider on the screen. Then all the ice breaks at once.',
};
