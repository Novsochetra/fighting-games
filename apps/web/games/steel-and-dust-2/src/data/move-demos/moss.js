const THORN_ROAD = [24, 56, 90, 124];
const MOON_ROAD = [24, 60, 96];
const SNARE = [22, 60];
// his first two heavies throw the near raider away, so the wall comes down on the one behind him
const WALL = [22, 59, 100];
const GROVE = [16, 40, -26];
const LANDING = [22, 44];

export const MOSS_DEMOS = {
  combos: [
    {
      id: 'sky',
      name: 'Thorns to the sky',
      steps: ['L1', 'L2', 'L3', 'L4', 'L5', 'follow', 'AL', 'AL2', 'AL3', 'AK'],
      raiders: [22, 50],
      tip: 'The fourth hit brings thorns out of the ground. The fifth throws a raider up. Keep ↑ held and you jump after him.',
    },
    {
      id: 'snare',
      name: 'Root Snare, then up',
      steps: ['K1', 'S1', 'UK', 'follow', 'AL', 'AL2', 'AL3', 'AK'],
      raiders: SNARE,
      tip: 'The roots hold him for a moment. That is your time to throw him up. Keep ↑ held and go after him.',
    },
    {
      id: 'road',
      name: 'Thorn Road',
      steps: ['K1', 'K2', 'K3'],
      raiders: THORN_ROAD,
      tip: 'The last cut brings up three thorns in a row. A slash wave flies on and hits the raider far away.',
    },
    {
      id: 'dive',
      name: 'Dive and thorns',
      steps: ['jump', 'ADK'],
      raiders: LANDING,
      tip: 'He drops on the raider and bounces off. Two thorns come up there and hit the next one too.',
    },
  ],
  techniques: {
    S1: {
      raiders: SNARE,
      tip: 'Roots run low along the ground and hold the near raider for a moment. Thorns come up under the far one.',
    },
    S2: {
      raiders: WALL,
      tip: 'Four thorns come up in a row, like a wall. They reach the raider at the back.',
    },
    S3: {
      raiders: GROVE,
      tip: 'He throws the raiders up. Thorns come up in front and behind.',
    },
    AS: {
      raiders: LANDING,
      tip: 'Start it high in the jump. He drops on the raider and bounces off. Two thorns come up there.',
    },
  },
  tuned: {
    heavy: {
      raiders: THORN_ROAD,
      tip: 'Slow and strong. The third one brings up thorns. Each one uses a little of your ULT bar.',
    },
    charge: {
      raiders: MOON_ROAD,
      tip: 'Hold it to the end, then let go. Four thorns come up, and a wave flies down the road.',
    },
    dive: {
      raiders: LANDING,
      tip: 'Drops you straight down on him. Two thorns come up there.',
    },
    K3: { raiders: THORN_ROAD },
    C2: { raiders: MOON_ROAD },
    ADK: { raiders: LANDING },
    S1: { raiders: SNARE },
    S2: { raiders: WALL },
    S3: { raiders: GROVE },
    AS: { raiders: LANDING },
  },
  ultimate:
    'He puts his sword in the ground. Thorns run out to both sides, then a big one comes up under every raider.',
};
