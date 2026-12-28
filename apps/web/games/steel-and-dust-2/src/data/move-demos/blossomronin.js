// the nearer one in front, as auto-aim turns him to whoever is nearest
const BOTH_SIDES = [18, -22];

export const BLOSSOMRONIN_DEMOS = {
  combos: [
    {
      id: 'sky',
      name: 'Falling Petal from the sky',
      steps: ['L1', 'L2', 'L3', 'L4', 'L5', 'follow', 'AL', 'AL2', 'AL3', 'AK', 'AS'],
      raiders: [22, 50],
      waits: { AL: 12 },
      tip: 'The fifth cut throws a raider up. Keep ↑ held and you jump after him. The last cut brings you both down.',
    },
    {
      id: 'turn',
      name: 'Turning Moon chase',
      steps: ['L1', 'L2', 'L3', 'LLK', 'follow', 'AL', 'AL2', 'AL3', 'AK'],
      raiders: [22, -28],
      tip: 'The third cut goes round him and hits the raider behind. Then he throws one up. Keep ↑ held and you jump after him.',
    },
    {
      id: 'dash',
      name: 'Dash and Running Cut',
      steps: ['dash', 'DA'],
      raiders: [30, 70],
      tip: 'The dash takes you past the first raider. The long sword cuts the next one.',
    },
    {
      id: 'moon',
      name: 'White Moon',
      steps: ['C2'],
      raiders: [24, 44, 64],
      tip: 'Hold it until the sparks turn gold, then let go. One wide cut hits them all.',
    },
  ],
  techniques: {
    S1: {
      raiders: [22, 44],
      tip: 'He slides in low behind a big pink moon. It throws the raiders far away.',
    },
    S2: {
      raiders: BOTH_SIDES,
      tip: 'The long sword goes round him. It hits the raider in front and the one behind.',
    },
    S3: {
      raiders: [22, 40],
      tip: 'He goes up with the raiders and cuts them again and again.',
    },
    AS: {
      raiders: [36, 56],
      tip: 'Start it high in the jump. He dives forward and cuts the raiders below.',
    },
  },
  tuned: {
    L3: { raiders: BOTH_SIDES },
    DL: { raiders: BOTH_SIDES },
    S2: { raiders: BOTH_SIDES },
    sweep: {
      raiders: BOTH_SIDES,
      tip: 'Hits low, under a shield. His long sword hits behind him, too.',
    },
  },
  ultimate:
    'He is gone in the petals, then he cuts from every side. It hits every raider on the screen.',
};
