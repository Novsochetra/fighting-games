const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// a machine as old as the sky that keeps the weight of all things: nothing carries him but his own moves
// (`hangs`), and a blow counts for only its `hard` share while his chest is shut. His sheet looks left
export const GRAVITY_WARDEN = {
  warden: {
    name: 'Gravity Warden',
    sprite: 'warden',
    facesLeft: true,
    hangs: true,
    halfWidth: 42,
    hurtShape: [22, 78, 46, 74],
    head: { ahead: 18, up: 68 },
    material: 'stone',
    fxStyle: 'sand',
    hard: 0.4,
    hp: 740,
    speed: 0.8,
    range: 38,
    palette: 'brute',
    weapon: 'hammer',
    voicePitch: 0.4,
    scale: 1,
    armor: true,
    boss: true,
    ownTells: true,
    comesLate: true,
    fightsAlone: true,
    flash: { lasts: 2, again: 16, lit: true },
    yields: {
      ...{ banner: 'The Warden is still', ends: 'warden', from: 'ends', isToldLater: true },
      ...{ low: true, holdsLoot: true, chestOff: 74, still: 90, apart: 26 },
    },
    guardPose: GUARD,
  },
};
