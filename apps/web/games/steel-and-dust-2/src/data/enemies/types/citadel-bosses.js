import { BOSS_BODIES } from '../boss-bodies.js';

const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// until his own frames are drawn the Ash King (Sdach Pheh, ស្ដេចផេះ) fights in Gravel Khan's body
// burnt to ash; met on the last road, he is the hardest of all to fell
export const CITADEL_BOSSES = {
  pheh: {
    name: 'Sdach Pheh',
    sprite: 'khanAsh',
    ...BOSS_BODIES.khan,
    hp: 350,
    speed: 0.65,
    range: 40,
    palette: 'brute',
    weapon: 'knife',
    voicePitch: 0.7,
    scale: 1.8,
    armor: true,
    boss: true,
    guardPose: GUARD,
  },
};
