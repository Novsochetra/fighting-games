const VINE_RAIDER = {
  name: 'Vine Raider',
  sprite: 'vineman',
  hp: 34,
  speed: 0.95,
  range: 26,
  palette: 'cutter',
  weapon: 'knife',
  voicePitch: 1.08,
  attackMove: 'chop',
  guardPose: { frontArm: 1.2, frontForearm: 0.2, weaponAngle: 0.1 },
};

// the raiders of the Phnom Kulen jungle: one drops in on a rope and hacks with a machete, one
// heaves rocks from afar, and a monkey they trained snatches the hero's dropped loot and runs
export const JUNGLE_RAIDERS = {
  vineman: {
    ...VINE_RAIDER,
    // it always drops in out of the trees (sim/stage/zones.js), hanging from its rope
    // (render/fighters/drop-rope.js)
    dropsIn: true,
    dropStrip: 'rope',
  },
  // where there are no trees to drop out of (Preah Khan) he comes on foot, and in as close as a hero on the
  // stage of a cart reaches, or neither would come nearer
  runner: { ...VINE_RAIDER, range: 20 },
  roller: {
    name: 'Boulder Thrower',
    sprite: 'roller',
    hp: 52,
    speed: 0.55,
    range: 120,
    palette: 'raider',
    weapon: 'none',
    voicePitch: 0.82,
    ranged: true,
    rangedMove: 'heave',
    keepAway: [80, 150],
    guardPose: { frontArm: 1, frontForearm: -0.6 },
  },
  // small and quick: its body is drawn low, but it takes blows over the height a hero swings at
  macaque: {
    name: 'Thief Monkey',
    sprite: 'macaque',
    hp: 18,
    speed: 1.5,
    range: 16,
    palette: 'raider',
    weapon: 'none',
    voicePitch: 1.6,
    attackMove: 'claw',
    thief: true,
    hurtShape: [8, 20, 16, 20],
    guardPose: { frontArm: 1, frontForearm: -0.6 },
  },
};
