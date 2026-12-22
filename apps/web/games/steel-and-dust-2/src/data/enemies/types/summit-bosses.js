import { BOSS_BODIES } from '../boss-bodies.js';

const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// the looters' chief on the top of Koh Ker's pyramid, the Stone Breaker (Me Thmor, មេថ្ម), grey
// with stone dust, a maul in his hands whose head is a block of the pyramid; until his own frames
// are drawn he fights in the Rust Colossus's body and moves
export const SUMMIT_BOSSES = {
  thmor: {
    name: 'Me Thmor',
    sprite: 'colossus',
    ...BOSS_BODIES.colossus,
    material: 'stone',
    hp: 340,
    speed: 0.55,
    range: 36,
    palette: 'brute',
    weapon: 'hammer',
    voicePitch: 0.55,
    scale: 2.0,
    armor: true,
    boss: true,
    guardPose: GUARD,
  },
};
