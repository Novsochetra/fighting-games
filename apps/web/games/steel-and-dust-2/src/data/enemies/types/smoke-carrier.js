// the Smoke Carrier lobs clay pots of smoking leaves that hide who stands where they break, fans the
// cloud on toward the hero and only pushes with the fan up close. `smoker` gives him his own brain
export const SMOKE_CARRIER = {
  smoker: {
    name: 'Smoke Carrier',
    sprite: 'smoker',
    hp: 40,
    speed: 0.6,
    range: 24,
    palette: 'raider',
    weapon: 'none',
    voicePitch: 0.95,
    ranged: true,
    smoker: true,
    airStrip: 'hop',
    guardPose: { frontArm: 1, frontForearm: -0.6 },
  },
};
