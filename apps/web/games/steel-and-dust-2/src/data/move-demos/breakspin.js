export const BREAKSPIN_DEMOS = {
  combos: [
    {
      id: 'shadow',
      name: 'Fire Shadow to the sky',
      steps: ['L1', 'L2', 'L3', 'L4', 'L5', 'follow', 'AL', 'AL2', 'AL3', 'AK'],
      raiders: [22, 50],
      tip: 'The fourth hit calls a fire shadow. The fifth throws them up. Keep ↑ held and go after them.',
    },
    {
      id: 'heavy',
      name: 'Windmill to Flying Kick',
      steps: ['K1', 'K2', 'K3'],
      raiders: [22, 90],
      tip: 'The last kick flies to the next raider. Then a fire shadow kicks him again.',
    },
    {
      id: 'dash',
      name: 'Dash and fire shadow',
      steps: ['dash', 'DA'],
      raiders: [62, 84],
      tip: 'You kick the first raider. The fire shadow kicks the one behind him too.',
    },
    {
      id: 'head',
      name: 'Kicks into Head Spin',
      steps: ['L1', 'L2', 'L3', 'L4', 'C2'],
      raiders: [22, 66],
      // a press while the fourth kick still runs uses up the hold, and he lets go before the full charge
      waits: { C2: 22 },
      tip: 'After four hits, hold K until the sparks turn gold, then let go. He spins on his head into them.',
    },
  ],
  techniques: {
    S1: { tip: 'One strong kick with fire on it. The raider flies far back and burns.' },
    S2: {
      raiders: [22, 74],
      tip: 'He spins low on the floor and hits many times. It goes under a shield.',
    },
    S3: {
      raiders: [22, 72],
      tip: 'He spins up on his hands and takes the raider up with him.',
    },
    AS: { tip: 'Start it high in the jump. He drops on the raider and flips back off him.' },
  },
  tuned: {
    K3: { raiders: [22, 90] },
    S2: { raiders: [22, 74] },
    S3: { raiders: [22, 72] },
  },
  ultimate: 'Use it when raiders stand all round you. His fire shadows fight with him.',
};
