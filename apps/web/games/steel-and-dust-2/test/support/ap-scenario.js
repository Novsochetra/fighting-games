import { MISSIONS } from '../../src/data/missions/index.js';

export const AP_SCENARIO = {
  mission: MISSIONS.findIndex((mission) => mission.theme === 'bengMealea'),
  boss: 'ap',
  seed: 2424,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 120,
  spawnBossAt: 30,
  scheduled: { 600: ['fill'], 1200: ['w2'], 2400: ['w3'], 3600: ['fill'] },
};
