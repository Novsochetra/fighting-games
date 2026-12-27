const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// his head, trunk and legs, in his own units (boss-bodies.js): never his wings or his crown's point, which
// a blow goes through
const BODY = {
  halfWidth: 26,
  hurtShape: [10, 53, 18, 53],
  head: { ahead: 0, up: 56 },
};

// the stone guardian of the walls at Preah Khan of Kampong Svay come to life, Krut (គ្រុឌ): he is
// calmed, not killed, and is stone again in his own niche
export const WALL_BOSSES = {
  krut: {
    name: 'Krut',
    sprite: 'krut',
    ...BODY,
    material: 'stone',
    fxStyle: 'sand',
    hp: 355,
    speed: 1.2,
    range: 38,
    palette: 'brute',
    weapon: 'none',
    voicePitch: 0.65,
    scale: 1.5,
    armor: true,
    boss: true,
    flash: { lasts: 2, again: 18, lit: true },
    // no stone while he is out of harm: a blow glances off his feathers
    glances: true,
    // `highest`: the row his talons go no higher than under blow after blow, or his crown would be behind the clock
    flies: { rise: 28, highest: 140, unseen: true },
    kneels: 'krutKneel',
    // he ends as a stone in the wall, and the road's last picture is his: his words lie low, the loot
    // waits until he is stone and comes up `chestOff` from his niche, and he stands there `still`
    // ticks before the clear, two heroes `apart` at the screen's edge
    yields: {
      ...{ banner: 'Krut is calm', ends: 'krut', from: 'start', low: true },
      ...{ holdsLoot: true, chestOff: 100, still: 180, apart: 26 },
    },
    guardPose: GUARD,
  },
};
