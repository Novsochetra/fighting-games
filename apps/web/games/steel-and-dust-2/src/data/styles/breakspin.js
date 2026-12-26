import { BREAKSPIN_TECHNIQUES } from './techniques/breakspin.js';

// a street dancer: quick, low and always turning, all kicks; finishers leave a shadow of fire that
// strikes the same blow again. He takes up no weapon, so only his bare-hand moves are ever used
export const BREAKSPIN_STYLE = {
  name: 'Street Fire',
  summary: 'Fast kicks and floor spins. Finishers leave a fire shadow that strikes again.',
  tempo: { startup: 0.9, recovery: 0.85, damage: 1, hitstop: 0, reach: 3 },
  moves: {
    L2: { name: 'High Kick', hitbox: [4, -32, 15, 12] },
    L3: { name: 'Low Spin', hitbox: [0, -16, 19, 16] },
    L4: { name: 'Back Kick', hitbox: [2, -34, 17, 16], sprite: ['side_kick', 2], shadows: 1 },
    L5: { name: 'Handstand', settle: 2 },
    LLK: { name: 'Rising Handstand' },
    K1: { name: 'Axe Kick', sprite: ['cleave', 2], settle: 3 },
    K2: {
      name: 'Windmill',
      hitbox: [-18, -20, 38, 20],
      sprite: ['spin_slash', 3],
      cycle: [3, 4],
      settle: 5,
    },
    K3: { name: 'Flying Kick', shadows: 1, burn: 90, sprite: ['side_kick', 2], settle: 2 },
    C2: {
      name: 'Head Spin',
      hitbox: [-14, -32, 34, 30],
      sprite: ['ult', 2],
      cycle: [2, 5],
      settle: 6,
    },
    UK: { name: 'Handstand Launcher' },
    DA: { name: 'Dash Kick', shadows: 1 },
    DL: { sprite: ['spin_slash', 3] },
    AL2: { name: 'Flip Kick' },
    AL3: { sprite: ['air_slash', 2] },
  },
  techniques: BREAKSPIN_TECHNIQUES,
  tryCombos: [
    'J J J J J: a fire shadow kicks with you, then the Handstand launches. Hold ↑ to follow, Air J J J K',
    'K K K: Axe Kick, Windmill, then Flying Kick with a fire shadow behind it',
    'K J, K K J, K K K J: Side Kick, Floor Sweep, Handstand Kick',
    'J J J J, hold K to max: Head Spin',
  ],
};
