const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// an alien hunter who slept in his broken ship on top of the mountain. His own moves carry him, not the road's physics
// (`hangs`), and a blow counts for only its `hard` share while he is not on his knee. His sheet looks left
export const PRISM_HUNTER = {
  prismHunter: {
    name: 'Prism Hunter',
    sprite: 'prismHunter',
    facesLeft: true,
    hangs: true,
    halfWidth: 40,
    hurtShape: [22, 96, 42, 94],
    head: { ahead: 26, up: 88 },
    material: 'stone',
    fxStyle: 'sand',
    hard: 0.4,
    hp: 1040,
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
      ...{
        banner: 'The hunter sleeps for good',
        ends: 'prismHunter',
        from: 'ends',
        isToldLater: true,
      },
      ...{ low: true, holdsLoot: true, chestOff: 74, still: 90, apart: 26 },
    },
    guardPose: GUARD,
  },
};
