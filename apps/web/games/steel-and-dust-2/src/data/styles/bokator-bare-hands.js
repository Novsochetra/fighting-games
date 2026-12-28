// no lion jumps over him and hides the blow: it lands with the lion's share of the damage in it
const alone = (damage) => ({ lions: 0, damage });

// Bokator with nothing in his hands: fists, shins, knees and heels, each in a strip of its own. The
// elbow is kept for two techniques, Elbow Crush and Falling Elbow. Each reaches as far as it is drawn
export const BOKATOR_BARE_HANDS = {
  L1: { hitbox: [4, -30, 20, 9], sprite: ['straight_fist', 1], settle: 2 },
  L2: { name: 'Shin Kick', hitbox: [4, -24, 24, 14], sprite: ['shin_kick', 2] },
  L3: { name: 'Body Knee', hitbox: [2, -32, 20, 18], sprite: ['body_knee', 2] },
  L4: { name: 'Back Kick', hitbox: [2, -32, 24, 16], sprite: ['back_kick', 3], ...alone(18) },
  L5: { name: 'Flying Knee', hitbox: [0, -50, 24, 38], sprite: ['flying_knee', 2] },
  LLK: { sprite: ['flying_knee', 2], hitbox: [0, -48, 26, 36] },
  K1: { hitbox: [4, -36, 24, 18], sprite: ['head_kick', 2] },
  K2: {
    hitbox: [-20, -42, 46, 28],
    sprite: ['tornado_kick', 2],
    cycle: [2, 6],
    cycleTicks: 1,
    hitstop: 4,
    settle: 7,
  },
  K3: { name: 'Flying Fist', hitbox: [2, -36, 30, 24], sprite: ['flying_fist', 2], ...alone(22) },
  C1: { hitbox: [4, -34, 30, 16], sprite: ['flying_fist', 2], heldIn: ['flying_fist', 1] },
  C2: {
    hitbox: [0, -38, 30, 34],
    sprite: ['fist_rush', 1],
    cycle: [1, 6],
    cycleTicks: 3,
    hitstop: 4,
    ...alone(9),
    settle: 7,
  },
  UK: { hitbox: [2, -46, 20, 36], sprite: ['rising_fist', 2] },
  UL: { name: 'Sky Kick', hitbox: [2, -54, 24, 44], sprite: ['sky_kick', 2] },
  DL: { hitbox: [2, -12, 28, 12], sprite: ['floor_sweep', 2] },
  DA: { name: 'Dash Knee', hitbox: [2, -34, 24, 20], sprite: ['dash_knee', 1], ...alone(16) },
  AL: { name: 'Air Knee', hitbox: [2, -30, 24, 18], sprite: ['air_knee', 1] },
  AL2: { hitbox: [3, -32, 22, 12], sprite: ['air_fist', 1] },
  AL3: { hitbox: [0, -32, 28, 20], sprite: ['air_kick', 2] },
  AK: { hitbox: [0, -34, 26, 30], sprite: ['heel_drop', 3] },
  S2: { hitbox: [0, -48, 28, 44], sprite: ['flying_knee', 2] },
};
