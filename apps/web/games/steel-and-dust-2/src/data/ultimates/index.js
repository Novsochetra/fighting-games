import { heroById } from '../heroes.js';
import { ABSOLUTE_ZERO } from './absolute-zero.js';
import { BLUE_CYCLONE } from './blue-cyclone.js';
import { CRIMSON_STORM } from './crimson-storm.js';
import { THOUSAND_CUTS } from './thousand-cuts.js';
import { NIGHT_OF_BLADES } from './night-of-blades.js';
import { PHOENIX_PYRE } from './phoenix-pyre.js';
import { POUNDING_LION } from './pounding-lion.js';
import { SHADOW_CREW } from './shadow-crew.js';
import { SILENT_BLOSSOM } from './silent-blossom.js';
import { STAMPEDE } from './stampede.js';
import { SWARM_NOVA } from './swarm-nova.js';
import { THORNWOOD } from './thornwood.js';
import { WRATH_OF_THUNDER } from './wrath-of-thunder.js';

export const ULTIMATES = {
  moss: THORNWOOD,
  firefly: SWARM_NOVA,
  antler: STAMPEDE,
  blue: ABSOLUTE_ZERO,
  ember: PHOENIX_PYRE,
  bokator: POUNDING_LION,
  angkor: THOUSAND_CUTS,
  breakspin: SHADOW_CREW,
  redstorm: CRIMSON_STORM,
  thundermaster: WRATH_OF_THUNDER,
  bluetiger: BLUE_CYCLONE,
  nightviper: NIGHT_OF_BLADES,
  blossomronin: SILENT_BLOSSOM,
};

export const ULT_START_STATES = new Set([
  'idle',
  'walk',
  'run',
  'attack',
  'air',
  'dash',
  'charge',
  'squat',
]);

export function ultimateOf(heroId) {
  return ULTIMATES[heroById(heroId).id];
}
