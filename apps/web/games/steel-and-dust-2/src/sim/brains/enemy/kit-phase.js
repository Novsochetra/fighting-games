import { BOSS_KITS } from '../../../data/enemies/boss-kits/index.js';
import { owesOpening } from './kit-turns.js';

const CALM = { pace: 1, cooldown: 1 };

export const healthShare = (boss) => boss.hp / boss.maxHp;

const isWorn = (boss, kit) => Boolean(kit?.phaseTwo) && healthShare(boss) <= kit.phaseTwo.below;

// below half health a boss turns, once he has shown what he opens a fight with (kit-turns.js)
const isTurned = (boss, kit) => isWorn(boss, kit) && !owesOpening(boss, kit);

// struck down to half before he has shown it, he is late with it
export const isLate = (boss, kit) => isWorn(boss, kit) && owesOpening(boss, kit);

export const bossTurned = (boss) => Boolean(boss) && isTurned(boss, BOSS_KITS[boss.kind]);

// a boss who has turned moves quicker, uses his skills more often and may chain them
export const phaseOf = (boss, kit) => (isTurned(boss, kit) ? kit.phaseTwo : CALM);
