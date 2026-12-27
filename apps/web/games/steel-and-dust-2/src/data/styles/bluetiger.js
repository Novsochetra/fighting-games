import { BLUETIGER_TECHNIQUES } from './techniques/bluetiger.js';

// a quick street fighter with nunchaku on a chain that lets out: short, fast strikes, then a whip that
// reaches across the road. He keeps to his own weapon, so only the bare-hand moves, which his grew
// from, are ever used
export const BLUETIGER_STYLE = {
  name: 'Tiger Chain',
  summary: 'Fast nunchaku and high kicks. The chain lets out to reach far.',
  tempo: { startup: 0.9, recovery: 0.85, damage: 1, hitstop: -1, reach: 2 },
  moves: {
    L1: { name: 'Nunchaku Strike', hitbox: [2, -36, 20, 30] },
    L2: { name: 'Over Strike', hitbox: [2, -40, 18, 34] },
    L3: { name: 'High Kick', hitbox: [0, -32, 24, 18] },
    L4: { name: 'Long Chain', hitbox: [4, -30, 50, 14] },
    L5: { name: 'Tiger Fist' },
    LLK: { name: 'Tiger Knee' },
    K1: { name: 'Double Slam', hitbox: [2, -44, 26, 44] },
    K2: {
      name: 'Chain Twirl',
      hitbox: [-4, -36, 32, 28],
      sprite: ['nunchaku_twirl', 1],
      cycle: [1, 5],
      cycleTicks: 2,
      settle: 6,
    },
    K3: {
      name: 'Crescent Kick',
      hitbox: [0, -36, 50, 28],
      forward: 4.5,
      sprite: ['crescent_kick', 3],
      settle: 4,
    },
    C1: { name: 'Chain Shot', hitbox: [4, -30, 52, 14] },
    C2: {
      name: 'Great Wheel',
      active: 24,
      multiHit: 5,
      hitstop: 3,
      hitbox: [-28, -46, 56, 46],
      sprite: ['chain_wheel', 1],
      cycle: [1, 5],
      cycleTicks: 3,
      settle: 6,
    },
    UK: { name: 'Rising Fist' },
    UL: { name: 'Lifting Fist' },
    DA: { name: 'Running Kick', hitbox: [2, -32, 24, 16], sprite: ['spin_slash', 3] },
    DL: { name: 'Floor Strike', hitbox: [2, -14, 26, 14] },
    AL: { name: 'Flying Kick', hitbox: [2, -20, 18, 14] },
    AL2: { name: 'Rising Kick', hitbox: [2, -40, 18, 28] },
    AL3: { name: 'Air Round Kick', hitbox: [0, -32, 24, 20] },
    AK: { name: 'Heel Drop', hitbox: [0, -26, 24, 26] },
    ADL: { name: 'Tiger Stomp' },
  },
  techniques: BLUETIGER_TECHNIQUES,
  tryCombos: [
    'K J: Tiger Rush, he flies at them in one long kick with blue fire on his foot',
    'K K J: Nunchaku Storm, the long chain goes round him and hits on both sides',
    'J J J J J, hold ↑ to follow, Air J J J, then Air K J: Comet Kick',
    'Hold K to max: Great Wheel, the chain turns round him like a wheel',
  ],
};
