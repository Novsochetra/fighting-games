const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// a warrior from another star whose ship lies under the temple. His own moves carry him, not the road's
// physics (`hangs`), and a blow counts for only its `hard` share while his helmet is shut. His sheet looks left
export const SIGNAL_TYRANT = {
  tyrant: {
    name: 'Signal Tyrant',
    sprite: 'tyrant',
    facesLeft: true,
    hangs: true,
    halfWidth: 42,
    hurtShape: [22, 92, 42, 90],
    head: { ahead: 16, up: 76 },
    material: 'stone',
    fxStyle: 'sand',
    hard: 0.4,
    hp: 760,
    speed: 1,
    range: 38,
    palette: 'brute',
    weapon: 'hammer',
    voicePitch: 0.5,
    scale: 1,
    armor: true,
    boss: true,
    ownTells: true,
    comesLate: true,
    fightsAlone: true,
    flash: { lasts: 2, again: 16, lit: true },
    yields: {
      ...{ banner: 'The signal is silent', ends: 'tyrant', from: 'ends', isToldLater: true },
      ...{ low: true, holdsLoot: true, chestOff: 74, still: 90, apart: 26 },
    },
    guardPose: GUARD,
  },
};
