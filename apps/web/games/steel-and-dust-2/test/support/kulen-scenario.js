import { MISSIONS } from '../../src/data/missions/index.js';

const MOUNTAIN = MISSIONS.findIndex((mission) => mission.theme === 'phnomKulen');
const RIVER = 1;
const CAVE = 2;
const scheduled = { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3000: ['fill'], 3600: ['w4'] };
const onTheMountain = { mission: MOUNTAIN, renderEvery: 240, scheduled };

// Phnom Kulen zone by zone, as the bot walks at the nearest raider and stands for good under a slinger
// waiting over the way into a zone: the river, then the cave up to the falls. Then the Prism Hunter,
// met on his crown and fought to his end
export const KULEN_SCENARIOS = {
  phnomKulen: { ...onTheMountain, zone: RIVER, seed: 1416, ticks: 2700, sampleEvery: 30 },
  phnomKulenFalls: { ...onTheMountain, zone: CAVE, seed: 1418, ticks: 5400, sampleEvery: 45 },
  prismHunter: {
    ...onTheMountain,
    zone: MISSIONS[MOUNTAIN].zones.length - 1,
    seed: 1417,
    ticks: 9900,
    sampleEvery: 45,
  },
};
