import { MISSIONS } from '../../src/data/missions/index.js';

const CITY = MISSIONS.findIndex((mission) => mission.theme === 'preahKhan');
// the roads up to this one, so a mission added after it leaves the words of these runs as recorded
const ROAD = MISSIONS.slice(0, CITY + 1).map(({ theme }) => theme);

// the bot never strikes stakes that bar an empty road, and would stand before some for good
const STRIKES = { from: 900, to: 9600, every: 75 };
const strikes = () => {
  const ticks = Array.from(
    { length: Math.ceil((STRIKES.to - STRIKES.from) / STRIKES.every) },
    (_, index) => STRIKES.from + index * STRIKES.every,
  );

  return Object.fromEntries(ticks.map((tick) => [tick, ['L']]));
};

const ON_THE_ROAD = {
  mission: CITY,
  road: ROAD,
  sampleEvery: 90,
  renderEvery: 240,
  scheduled: {
    ...strikes(),
    600: ['fill'],
    1200: ['w3'],
    2400: ['w2'],
    3000: ['fill'],
    3600: ['w4'],
  },
};

// the bot plays the road in two halves, as one run of it all took longer than a busy machine gives a test. First the
// raider out of his mound, the elephant with the carts in chase, and up to the wall. Drawing takes chances too, so new
// art or another raider may end a run early: regression/preah-khan-runs.test.js tells
export const PREAH_KHAN_SCENARIO = { ...ON_THE_ROAD, seed: 2729, ticks: 9600 };

// then from the wall through the roof, the galleries and the raft to Krut, met in his court
export const PREAH_KHAN_TEMPLE_SCENARIO = { ...ON_THE_ROAD, zone: 2, seed: 2743, ticks: 8100 };

// and with this one Krut shows every skill of his, both his storms too, bows and turns to stone, and the
// clear card comes up
export const KRUT_SCENARIO = {
  mission: CITY,
  road: ROAD,
  boss: 'krut',
  seed: 2685,
  ticks: 6180,
  sampleEvery: 45,
  renderEvery: 120,
  spawnBossAt: 30,
  scheduled: { 600: ['fill'], 1200: ['w2'], 2400: ['w3'], 3600: ['fill'] },
};
