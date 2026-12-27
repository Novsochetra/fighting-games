import { NIGHTVIPER_TECHNIQUES } from './techniques/nightviper.js';

// a quick street fighter with two short swords: she stands close and cuts on both sides before a
// raider can lift his arm. She keeps to her own blades, so only the sword's moves, which hers grew
// from, are ever used
export const NIGHTVIPER_STYLE = {
  name: 'Twin Shadow',
  summary: 'Two swords, very fast. She cuts close, and her heavy blows leave violet arcs.',
  tempo: { startup: 0.75, recovery: 0.8, damage: 1, hitstop: -3, reach: 3 },
  moves: {
    L1: { name: 'Left Cut' },
    L2: { name: 'Right Cut', hitbox: [2, -34, 28, 22] },
    L3: { name: 'Twin Spin', hitbox: [-20, -34, 42, 22] },
    L4: { name: 'Twin Stab', hitbox: [4, -30, 30, 14] },
    L5: { name: 'Shadow Climb' },
    LLK: { name: 'Rising Twins' },
    K1: { name: 'Double Drop', hitbox: [0, -44, 28, 44] },
    K2: {
      name: 'Cross Cuts',
      active: 16,
      hitbox: [-10, -46, 36, 46],
      sprite: ['cross_cuts', 1],
      cycle: [1, 3],
      cycleTicks: 4,
      settle: 4,
    },
    K3: {
      name: 'Violet Lunge',
      waveDamage: 0,
      damage: 14,
      forward: 3,
      hitbox: [2, -44, 46, 34],
      sprite: ['twin_lunge', 1],
      settle: 2,
    },
    C1: { name: 'Night Step' },
    C2: { name: 'Violet Moon', hitbox: [-4, -48, 48, 48], sprite: ['moon_cut', 2], settle: 3 },
    UK: { name: 'Sky Twins' },
    UL: { name: 'Night Rise' },
    DA: { name: 'Dash Cut' },
    DL: { name: 'Low Twins' },
    AL: { name: 'Air Twins' },
    AL2: { name: 'Air Upcut' },
    AL3: {
      name: 'Air Wheel',
      hitbox: [-22, -34, 48, 30],
      sprite: ['blade_air', 7],
      drawnFrom: 7,
      cycle: [7, 9],
      cycleTicks: 2,
      settle: 9,
    },
    AK: { name: 'Falling Moon', hitbox: [0, -44, 32, 46] },
    ADK: { name: 'Twin Plunge' },
    ADL: { name: 'Pogo Twins' },
  },
  techniques: NIGHTVIPER_TECHNIQUES,
  tryCombos: [
    'K J: Violet Arrow, she rushes in behind both swords and cuts four times',
    'J J J J J, hold ↑ to follow, Air J J J, then Air K J: Fang Drop',
    'K K J: Viper Ring, a ring of blades that cuts on both sides',
    'Hold K to max: Violet Moon, a great cut that sends a wave across the screen',
  ],
};
