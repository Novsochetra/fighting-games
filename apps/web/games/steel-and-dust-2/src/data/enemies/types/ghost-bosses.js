const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// the ghost of the fallen sanctuary (អាប), a head and its long hair afloat in its own light. She has
// no body to throw down, no voice to shout with and nobody to call: beaten, she goes home
export const GHOST_BOSSES = {
  ap: {
    name: 'The Ap',
    sprite: 'ap',
    // from her crown down the hang of her hair, round the middle of her face
    hurtShape: [10, 16, 20, 51],
    head: { ahead: 0, up: 18 },
    halfWidth: 16,
    hp: 330,
    speed: 0.75,
    range: 38,
    palette: 'brute',
    weapon: 'none',
    voicePitch: 1,
    scale: 1.5,
    armor: true,
    boss: true,
    guardPose: GUARD,
    floats: true,
    fightsAlone: true,
    hushed: true,
    goldWash: 0.38,
    ownTells: true,
    comesLate: true,
    yields: { banner: 'Her light goes home', sound: 'apGoes', ends: 'ap', ticks: 120 },
  },
};
