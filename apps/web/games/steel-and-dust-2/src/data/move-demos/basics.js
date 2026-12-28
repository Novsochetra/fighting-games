import { tunedDemo } from './index.js';
import { ultimateDemo } from './ultimate.js';

const NOBODY = [];

const BASICS = [
  {
    kind: 'move',
    id: 'run',
    name: 'Run',
    steps: ['runRight', 'runLeft'],
    raiders: NOBODY,
    tip: 'Hold a direction and you run that way.',
  },
  {
    kind: 'move',
    id: 'jump',
    name: 'Jump',
    steps: ['jump', 'leap'],
    raiders: NOBODY,
    waits: { leap: 50 },
    tip: 'Hold a direction as you jump and you leap that way.',
  },
  {
    kind: 'move',
    id: 'dash',
    name: 'Dash',
    steps: ['dash', 'jump', 'dash'],
    raiders: NOBODY,
    waits: { jump: 40, dash: 10 },
    tip: 'Nothing can hit you in the dash. It works once in the air, too.',
  },
  {
    kind: 'fight',
    id: 'light',
    name: 'Light attack',
    steps: ['L1', 'L2', 'L3', 'L4', 'L5'],
    raiders: [16, 34],
    tip: 'Fast hits. They fill your ULT bar. Keep hitting for a five-hit combo.',
  },
  {
    kind: 'fight',
    id: 'heavy',
    name: 'Heavy attack',
    steps: ['K1', 'K2', 'K3'],
    raiders: [22, 40],
    tip: 'Slow and strong. Each one uses a little of your ULT bar.',
  },
  {
    kind: 'fight',
    id: 'charge',
    name: 'Charged heavy',
    steps: ['C2'],
    raiders: [22, 50],
    tip: 'Hold it to charge, then let go. The longer you hold, the harder it hits.',
  },
  {
    kind: 'fight',
    id: 'launcher',
    name: 'Launcher',
    steps: ['UK', 'follow'],
    tip: 'Throws a raider up. Keep ↑ held and you jump after him.',
  },
  {
    kind: 'fight',
    id: 'sweep',
    name: 'Low sweep',
    steps: ['DL'],
    tip: 'Hits low, under a shield.',
  },
  {
    kind: 'fight',
    id: 'rising',
    name: 'Rising strike',
    steps: ['UL'],
    tip: 'Lifts you into the air with the raider.',
  },
  {
    kind: 'fight',
    id: 'pogo',
    name: 'Air pogo',
    steps: ['jump', 'ADL'],
    tip: 'Bounces you off his head, up to three times a jump.',
  },
  {
    kind: 'fight',
    id: 'dive',
    name: 'Air dive',
    steps: ['jump', 'ADK'],
    tip: 'Drops you straight down on him.',
  },
];

export const basicDemosOf = (heroId) => [
  ...BASICS.map((demo) => tunedDemo(heroId, demo)),
  {
    ...ultimateDemo(heroId),
    kind: 'ultimate',
    name: 'Ultimate',
    tip: 'Ready when half the ULT bar is full. It hits every raider on the screen.',
  },
];
