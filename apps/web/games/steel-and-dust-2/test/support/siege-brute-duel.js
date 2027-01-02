import { MISSIONS } from '../../src/data/missions/index.js';
import { bossDuel } from './boss-duel.js';

export { heal } from './boss-duel.js';

const fight = bossDuel({
  mission: MISSIONS.find((one) => one.theme === 'taProhm'),
  kind: 'siegeBrute',
  rises: 'siegeRise',
});

export const { zone: court, arena, playMove } = fight;
export const meetSiegeBrute = fight.meet;
export const duelWithSiegeBrute = fight.duel;
