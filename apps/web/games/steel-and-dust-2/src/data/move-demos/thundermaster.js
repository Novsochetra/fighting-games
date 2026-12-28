const LINE = [22, 50, 80];
// with auto-aim, as on a phone, he turns to the raider nearest him, so that one stands in front
const BOTH_SIDES = [-18, 16, 40];
const SHOCK_ROAD = [-60, 22, 60];
const FALL_ROAD = [-40, 22, 60];

// his third heavy throws a raider out of the spin's reach, so the spin lifts one his low sweep put
// down, who is back on his feet by then
const SKY_SPIN = {
  steps: ['DL', 'K1', 'K2', 'K3', 'S3'],
  raiders: [17, 31],
  waits: { K1: 24 },
};

export const THUNDERMASTER_DEMOS = {
  combos: [
    {
      id: 'falling',
      name: 'Falling Thunder from the sky',
      steps: ['L1', 'L2', 'L3', 'L4', 'L5', 'follow', 'AL', 'AL2', 'AL3', 'AK', 'AS'],
      raiders: [22, 50],
      waits: { AL: 28 },
      tip: 'The fifth hit throws him up. Keep ↑ held and you jump after him. The last hit comes down with thunder.',
    },
    {
      id: 'lift',
      name: 'Storm Lift and thunder',
      steps: ['L1', 'L2', 'LLK', 'follow', 'AK', 'AS'],
      raiders: [-26, 22, 60],
      tip: 'The quick way up. Hit him down with K, then J: thunder runs down the road both ways.',
    },
    {
      id: 'line',
      name: 'Iron Rush',
      steps: ['C1'],
      raiders: LINE,
      tip: 'Hold it a little, then let go. The long staff hits all three in the line.',
    },
    {
      id: 'earth',
      name: 'Earth Thunder',
      steps: ['C2'],
      raiders: SHOCK_ROAD,
      tip: 'Hold it to the max, then let go. A shock runs down the road both ways.',
    },
  ],
  techniques: {
    S1: { raiders: LINE, tip: 'A long lunge. The lightning at the tip hits far ahead.' },
    S2: {
      raiders: BOTH_SIDES,
      tip: 'He hits in front and behind. Use it when they are all round you.',
    },
    S3: {
      ...SKY_SPIN,
      tip: 'Sweep him down first. He gets up as the spin starts, and it lifts him into the air.',
    },
    AS: {
      raiders: FALL_ROAD,
      tip: 'He comes down with thunder. A shock runs down the road both ways.',
    },
  },
  tuned: {
    heavy: { raiders: BOTH_SIDES },
    charge: { raiders: SHOCK_ROAD },
    K2: { raiders: BOTH_SIDES },
    C1: { raiders: LINE },
    C2: { raiders: SHOCK_ROAD },
    S1: { raiders: LINE },
    S2: { raiders: BOTH_SIDES },
    S3: SKY_SPIN,
    AS: { raiders: FALL_ROAD },
  },
  ultimate:
    'Use it when raiders stand all round you. He hits them all, then lightning strikes his staff.',
};
