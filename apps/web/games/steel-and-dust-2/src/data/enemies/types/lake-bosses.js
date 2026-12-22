import { BOSS_BODIES } from '../boss-bodies.js';

// the boss of the Tonle Sap, waiting in the flooded forest at the lake's end
const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

export const LAKE_BOSSES = {
  crocKing: {
    name: 'Crocodile King',
    sprite: 'crocKing',
    ...BOSS_BODIES.crocKing,
    material: 'shell',
    hp: 320,
    speed: 0.7,
    range: 56,
    palette: 'brute',
    weapon: 'none',
    voicePitch: 0.7,
    // long and low: at this scale he lies as long as the raft's middle
    scale: 1.25,
    // he rises out of his own pool behind the raft, ahead of the hero: not off the boardwalk the
    // hero has just walked, nor out of the stone of the tower that closes the road
    surfaces: true,
    armor: true,
    boss: true,
    guardPose: GUARD,
  },
};
