import { MISSIONS } from '../../src/data/missions/index.js';

const HILL = MISSIONS.findIndex((mission) => mission.theme === 'phnomDa');

export const PHNOM_DA_SCENARIO = {
  mission: HILL,
  seed: 2121,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 240,
  scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3000: ['fill'], 3600: ['w4'] },
};

export const YEAK_SCENARIO = {
  mission: HILL,
  boss: 'yeak',
  seed: 2122,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 120,
  spawnBossAt: 30,
  scheduled: { 600: ['fill'], 1200: ['w2'], 2400: ['w3'], 3600: ['fill'] },
};
