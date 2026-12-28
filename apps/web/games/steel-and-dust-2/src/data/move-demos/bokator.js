// `raiders` is how far from him his raiders stand, and `waits` the ticks a step holds back so that its
// blow lands; `tuned` is the same for a demo of the Moves or Controls tab, by its id
export const BOKATOR_DEMOS = {
  combos: [
    {
      id: 'sky',
      name: 'Flying Knee to the sky',
      steps: ['L1', 'L2', 'L3', 'L4', 'L5', 'follow', 'AL', 'AL2', 'AL3', 'AK'],
      raiders: [22, 50],
      waits: { AL: 12 },
      tip: 'The fifth hit throws them up. Keep ↑ held and you jump after them.',
    },
    {
      id: 'knee',
      name: 'Rising Knee chase',
      steps: ['L1', 'L2', 'LLK', 'follow', 'AL', 'AL2', 'AL3', 'AK'],
      waits: { AL: 8 },
      tip: 'The quick way into the air: two light hits, one heavy, then go after him.',
    },
    {
      id: 'dash',
      name: 'Dash and knee',
      steps: ['dash', 'DA'],
      raiders: [70, 100],
      tip: 'Nothing can hit you in the dash. The knee comes in right after it.',
    },
    {
      id: 'rush',
      name: 'Tiger Rush',
      steps: ['C2'],
      raiders: [22, 50],
      tip: 'Hold it until the sparks turn gold, then let go. Fists first, then a knee and two kicks.',
    },
  ],
  techniques: {
    S1: { tip: 'Small hits do not stop him in this one. The raider falls down.' },
    S2: {
      raiders: [22, 74],
      tip: 'The kick carries you on to the next raider, and the knee throws him up.',
    },
    S3: {
      raiders: [16, 100],
      tip: 'He rushes in, and a gold lion jumps on the raiders ahead.',
    },
    AS: { tip: 'Start it high in the jump. He drops on the raider and bounces off.' },
  },
  tuned: { S2: { raiders: [16, 74] }, S3: { raiders: [16, 100] } },
  ultimate: 'Use it when raiders stand all round you. He goes to each one.',
};
