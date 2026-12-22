import { BOSS_BODIES } from '../boss-bodies.js';

const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// until his own frames are drawn the Lamplighter fights in the Storm Djinn's body and moves
export const HILL_BOSSES = {
  lamplighter: {
    name: 'Me Chongkieng',
    sprite: 'djinnFog',
    ...BOSS_BODIES.djinn,
    material: 'sand',
    hp: 320,
    speed: 0.7,
    range: 38,
    palette: 'brute',
    weapon: 'none',
    voicePitch: 0.8,
    scale: 1.5,
    armor: true,
    boss: true,
    guardPose: GUARD,
  },
};
