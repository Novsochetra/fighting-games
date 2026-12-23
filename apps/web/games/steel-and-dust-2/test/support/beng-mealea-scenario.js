import { MISSIONS } from '../../src/data/missions/index.js';

// over the causeway's two breaches and the crossing into the Rubble Field, on a seed whose bot gets that
// far
export const BENG_MEALEA_SCENARIO = {
  mission: MISSIONS.findIndex((mission) => mission.theme === 'bengMealea'),
  seed: 2428,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 240,
  scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3000: ['fill'], 3600: ['w4'] },
};
