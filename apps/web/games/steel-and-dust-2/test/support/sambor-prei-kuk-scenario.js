import { MISSIONS } from '../../src/data/missions/index.js';

const CITY = MISSIONS.findIndex((mission) => mission.theme === 'samborPreiKuk');

// with this seed the bot fells the dead tree and goes over the gully on it, then boards the raft
export const SAMBOR_PREI_KUK_SCENARIO = {
  mission: CITY,
  seed: 2226,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 240,
  scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3000: ['fill'], 3600: ['w4'] },
};

export const SINGHA_SCENARIO = {
  mission: CITY,
  boss: 'singha',
  seed: 2221,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 120,
  spawnBossAt: 30,
  scheduled: { 600: ['fill'], 1200: ['w2'], 2400: ['w3'], 3600: ['fill'] },
};
