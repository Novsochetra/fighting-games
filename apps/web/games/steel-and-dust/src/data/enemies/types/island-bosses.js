import { BOSS_BODIES } from '../boss-bodies.js';

const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// until his own frames are drawn the Anchor Chief (Me Yutthka, មេយុថ្កា) fights in the Rust
// Colossus's body and moves
export const ISLAND_BOSSES = {
  yutthka: {
    name: 'Me Yutthka',
    sprite: 'colossus',
    ...BOSS_BODIES.colossus,
    material: 'metal',
    hp: 340,
    speed: 0.55,
    range: 38,
    palette: 'brute',
    weapon: 'hammer',
    voicePitch: 0.5,
    scale: 2.0,
    armor: true,
    boss: true,
    guardPose: GUARD,
    fxStyle: 'sea',
    // and he slams on the Colossus's spike-line frames, which throw no rock of their own
    strips: { slam: 'spikeLine' },
  },
};
