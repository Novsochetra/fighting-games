const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// a diving machine from another world with its small pilot behind a round window (ស្ដេចបាតបឹង): nothing moves him but
// his own moves (`hangs`), and a blow counts for only its `hard` share while the window is shut. His sheet looks left
export const PRESSURE_KING = {
  pressureKing: {
    name: 'The Pressure King',
    sprite: 'pressureKing',
    facesLeft: true,
    hangs: true,
    halfWidth: 92,
    hurtShape: [44, 112, 94, 112],
    head: { ahead: 0, up: 80 },
    material: 'metal',
    fxStyle: 'sea',
    hard: 0.5,
    hp: 820,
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
      ...{ banner: 'The King is out of steam', ends: 'king', from: 'ends', isToldLater: true },
      ...{ low: true, holdsLoot: true, chestOff: 74, still: 60, apart: 26 },
    },
    guardPose: GUARD,
  },
};
