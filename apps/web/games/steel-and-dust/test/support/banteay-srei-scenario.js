import { MISSIONS } from '../../src/data/missions/index.js';

const CITADEL = MISSIONS.findIndex((mission) => mission.theme === 'banteaySrei');

export const BANTEAY_SREI_SCENARIO = {
  mission: CITADEL,
  seed: 2020,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 240,
  scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3000: ['fill'], 3600: ['w4'] },
};

export const PHEH_SCENARIO = {
  mission: CITADEL,
  boss: 'pheh',
  seed: 2021,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 120,
  spawnBossAt: 30,
  scheduled: { 600: ['fill'], 1200: ['w2'], 2400: ['w3'], 3600: ['fill'] },
};
