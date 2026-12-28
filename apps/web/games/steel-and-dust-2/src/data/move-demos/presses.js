import { CHARGE_LEVEL1, CHARGE_MAX } from '../../config.js';

// how many ticks he runs on before the direction is let go
const RUN_ON = 40;

const LIGHT = { action: 'light', keys: 'J' };
const HEAVY = { action: 'heavy', keys: 'K' };
const RIGHT = { with: 'right', keys: '→', keeps: RUN_ON };
const LEFT = { with: 'left', keys: '←', keeps: RUN_ON };
const JUMP = { action: 'jump', keys: 'Space', touch: 'JUMP' };
const DASH = { action: 'dash', keys: 'Shift', touch: 'DASH' };
// up held as a launcher lands jumps after the raider
const FOLLOW = { with: 'up', keys: 'hold ↑' };

// the dash runs this many ticks before the blow out of it
const DASH_FIRST = 9;
const A_WHILE = CHARGE_LEVEL1 + 6;
const TO_THE_MAX = CHARGE_MAX + 4;

export const DEMO_PRESSES = {
  L1: LIGHT,
  L2: LIGHT,
  L3: LIGHT,
  L4: LIGHT,
  L5: LIGHT,
  LLK: HEAVY,
  K1: HEAVY,
  K2: HEAVY,
  K3: HEAVY,
  C1: { ...HEAVY, holdFor: A_WHILE, keys: 'hold K' },
  C2: { ...HEAVY, holdFor: TO_THE_MAX, keys: 'hold K' },
  UK: { ...HEAVY, with: 'down', keys: '↓ + K' },
  UL: { ...LIGHT, with: 'up', keys: '↑ + J' },
  DL: { ...LIGHT, with: 'down', keys: '↓ + J' },
  DA: { ...LIGHT, waits: DASH_FIRST },
  AL: LIGHT,
  AL2: LIGHT,
  AL3: LIGHT,
  AK: HEAVY,
  ADK: { ...HEAVY, with: 'down', keys: '↓ + K' },
  ADL: { ...LIGHT, with: 'down', keys: '↓ + J' },
  S1: LIGHT,
  S2: LIGHT,
  S3: LIGHT,
  AS: LIGHT,
  runRight: RIGHT,
  runLeft: LEFT,
  jump: JUMP,
  leap: { ...JUMP, with: 'right', keys: '→ + Space', touch: '→ + JUMP' },
  dash: DASH,
  follow: FOLLOW,
  ult: { action: 'ult', keys: 'L' },
};
