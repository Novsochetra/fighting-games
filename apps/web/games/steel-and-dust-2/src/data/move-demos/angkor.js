const ON_BOTH_SIDES = [-22, 22, 66];
// he is on his way down as he starts, or the ring of the Air Wheel goes over the top of the picture
const LOW_ENOUGH = { AL: 26 };

export const ANGKOR_DEMOS = {
  combos: [
    {
      id: 'wheel',
      name: 'Up, then Falling Wheel',
      steps: ['L1', 'L2', 'L3', 'L4', 'L5', 'follow', 'AL', 'AL2', 'AL3', 'AK', 'AS'],
      raiders: [22, 50],
      waits: LOW_ENOUGH,
      tip: 'The fifth hit throws a raider up. Keep ↑ held and you go after him. Then roll down on them both.',
    },
    {
      id: 'sunrise',
      name: 'Level Turn and Sun Rise',
      steps: ['L1', 'L2', 'L3', 'LLK', 'follow', 'AL', 'AL2', 'AL3', 'AK'],
      raiders: [-22, 22],
      waits: LOW_ENOUGH,
      tip: 'The third cut goes all round him, so it hits the raider behind him, too.',
    },
    {
      id: 'reap',
      name: 'Low Reap and Golden Line',
      steps: ['DL', 'K1', 'S1'],
      raiders: [22, 34],
      tip: 'The sweep lifts them. The heavy cut and the rush hit them before they land.',
    },
    {
      id: 'road',
      name: 'Long Road',
      steps: ['C1'],
      raiders: [40, 74],
      tip: 'Hold it for a moment, then let go. His sword is long: one cut hits them both.',
    },
  ],
  techniques: {
    S1: { raiders: [22, 64], tip: 'He rushes in behind his sword. It cuts three times.' },
    S2: {
      raiders: ON_BOTH_SIDES,
      tip: 'He turns and turns. It cuts in front of him and behind him.',
    },
    S3: {
      raiders: [22, 40, 66],
      tip: 'He stands still and stabs very fast. It reaches far in front of him.',
    },
    AS: { raiders: [26, 44], tip: 'He rolls down out of the air and cuts all who stand there.' },
  },
  tuned: { S2: { raiders: ON_BOTH_SIDES }, AL3: { waits: LOW_ENOUGH } },
  ultimate: 'He cuts them all in the dark. Then every cut lands at once.',
};
