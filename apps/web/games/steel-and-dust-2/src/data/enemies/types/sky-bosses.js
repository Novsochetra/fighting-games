import { BOSS_BODIES } from '../boss-bodies.js';

const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// the raiders' warlord who rides the wind up the cliff at Preah Vihear's edge; until his own
// frames are drawn he fights in the Storm Djinn's body and moves
export const SKY_BOSSES = {
  khleng: {
    name: 'Kite Lord',
    sprite: 'djinn',
    ...BOSS_BODIES.djinn,
    material: 'sand',
    hp: 320,
    speed: 0.7,
    range: 38,
    palette: 'brute',
    weapon: 'none',
    voicePitch: 0.85,
    scale: 1.5,
    armor: true,
    boss: true,
    guardPose: GUARD,
  },
};
