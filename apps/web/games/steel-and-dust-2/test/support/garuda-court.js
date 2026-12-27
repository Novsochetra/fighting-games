import { MISSIONS } from '../../src/data/missions/index.js';
import { krutArena } from './krut-arena.js';

const mission = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
const { zones } = MISSIONS[mission];
const court = zones.at(-1);

export const COURT = { mission, zone: zones.length - 1, left: court.left };

// Krut met in his own court on the road, not in the one krut-court.js opens
export const inHisCourt = (more = {}) => krutArena({ ...COURT, ...more });
