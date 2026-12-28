// his second heavy throws the one in front out of the spin's reach, so the spin takes the next one
const ONE_BEHIND = [22, 50];

export const FIREFLY_DEMOS = {
  combos: [
    {
      id: 'sky',
      name: 'Swarm to the sky',
      steps: ['L1', 'L2', 'L3', 'L4', 'L5', 'follow', 'AL', 'AL2', 'AL3', 'AK', 'AS'],
      raiders: [22, 50],
      waits: { AL: 24 },
      tip: 'The fourth and fifth hits let fireflies out. Keep ↑ held and you jump after him. More fireflies come in the air.',
    },
    {
      id: 'flurry',
      name: 'Three cuts in one',
      steps: ['L1', 'L2', 'L3', 'LLK', 'follow', 'AL', 'AL2', 'AL3', 'AK'],
      raiders: [22, 34],
      tip: 'The third J cuts three times. Then K throws him up. The spin in the air lets two fireflies out.',
    },
    {
      id: 'rain',
      name: 'Up, then rain',
      steps: ['UK', 'follow', 'AK', 'AS'],
      waits: { AK: 12 },
      tip: 'Throw him up, jump after him and hit him down. Then four fireflies fly down and sting him.',
    },
    {
      id: 'six',
      name: 'Six fireflies',
      steps: ['C2'],
      raiders: [30, 110],
      tip: 'Hold it to the end, then let go. Six fireflies sting the near raider. The wave hits the far one.',
    },
  ],
  techniques: {
    S1: {
      raiders: [16, 40],
      tip: 'He runs far down the road in a blur. He hits them again and again and pushes them along.',
    },
    S2: {
      raiders: ONE_BEHIND,
      tip: 'He spins right through the raider and hits him again and again. Two fireflies sting him, too.',
    },
    S3: {
      raiders: [22, 40],
      tip: 'The third K lets four fireflies out. This cut lets out six more. They all sting the raider near you.',
    },
    AS: {
      tip: 'Start it high in the jump. His spin hits the raider first. Then four fireflies fly down and sting him.',
    },
  },
  tuned: { S2: { raiders: ONE_BEHIND } },
  ultimate:
    'He goes up, and his fireflies find every raider on the screen. Then they fly back, and a big light hits them all.',
};
