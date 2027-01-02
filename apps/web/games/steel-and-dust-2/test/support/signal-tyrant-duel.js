import { MISSIONS } from '../../src/data/missions/index.js';
import { bossDuel } from './boss-duel.js';

export { heal } from './boss-duel.js';

const fight = bossDuel({
  mission: MISSIONS.find((one) => one.theme === 'banteaySreiDawn'),
  kind: 'tyrant',
  rises: 'tyrantRise',
});

export const { zone: platform, arena, playMove } = fight;
export const meetSignalTyrant = fight.meet;
export const duelWithSignalTyrant = fight.duel;
