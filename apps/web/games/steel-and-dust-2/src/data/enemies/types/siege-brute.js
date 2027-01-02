const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// a soldier of a far war who walks with his own furnace on his back. His own moves carry him, not the road's
// physics (`hangs`), and a blow counts for only its `hard` share while his belly is shut. His sheet looks left
export const SIEGE_BRUTE = {
  siegeBrute: {
    name: 'Siege Brute',
    sprite: 'siegeBrute',
    facesLeft: true,
    hangs: true,
    halfWidth: 46,
    hurtShape: [34, 88, 64, 86],
    head: { ahead: 40, up: 74 },
    material: 'stone',
    fxStyle: 'sand',
    hard: 0.4,
    hp: 720,
    speed: 1,
    range: 38,
    palette: 'brute',
    weapon: 'hammer',
    voicePitch: 0.45,
    scale: 1,
    armor: true,
    boss: true,
    ownTells: true,
    comesLate: true,
    fightsAlone: true,
    flash: { lasts: 2, again: 16, lit: true },
    yields: {
      ...{ banner: 'The siege is over', ends: 'siegeBrute', from: 'ends', isToldLater: true },
      ...{ low: true, holdsLoot: true, chestOff: 74, still: 60, apart: 26 },
    },
    guardPose: GUARD,
  },
};
