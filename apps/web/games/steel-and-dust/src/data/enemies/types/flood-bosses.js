import { BOSS_BODIES } from '../boss-bodies.js';

const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// the giant who guards Phnom Da's door (យក្សភ្នំដា). He wades beside the causeway the heroes fight
// on, and nobody kills him: beaten he bows, climbs back onto his pedestal and is stone again
export const FLOOD_BOSSES = {
  yeak: {
    name: 'Yeak Phnom Da',
    sprite: 'yeak',
    ...BOSS_BODIES.yeak,
    material: 'metal',
    // so big and slow a man is always in reach of a blade and blocks nothing, so he needs more of it
    // than the bosses of his day to last as long as they do
    hp: 540,
    speed: 0.5,
    range: 50,
    palette: 'brute',
    weapon: 'hammer',
    voicePitch: 0.5,
    scale: 2,
    armor: true,
    boss: true,
    wades: true,
    // how long he takes to come round, and how far past him a hero gets before he does
    turns: { ticks: 16, past: 14 },
    surfaces: { ticks: 116, depth: 116, line: 0 },
    yields: { banner: 'The guardian yields' },
    guardPose: GUARD,
    fxStyle: 'flood',
  },
};
