import { MISSIONS } from '../../src/data/missions/index.js';

const ISLAND_ROAD = MISSIONS.findIndex((mission) => mission.theme === 'neakPean');
const scheduled = { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3000: ['fill'], 3600: ['w4'] };
const road = { mission: ISLAND_ROAD, ticks: 4800, sampleEvery: 30, renderEvery: 240, scheduled };

// Neak Pean alone and for two from its first zone, and the False Naga, which can only be fought
// on its island, so its run starts in that zone and it rises as in play
export const NEAK_PEAN_SCENARIOS = {
  neakPean: { ...road, seed: 2525 },
  neakPeanCoop: { ...road, seed: 2526, partner: 'ember' },
  falseNaga: {
    ...road,
    seed: 2527,
    zone: MISSIONS[ISLAND_ROAD].zones.length - 1,
    renderEvery: 120,
  },
};
