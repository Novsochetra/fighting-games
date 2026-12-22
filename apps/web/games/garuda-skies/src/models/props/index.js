import { FROZEN_PROPS } from './frozen.js';
import { ISLAND_PROPS } from './island.js';
import { TEMPLE_PROPS } from './temples.js';

export const PROP_MODELS = { ...ISLAND_PROPS, ...FROZEN_PROPS, ...TEMPLE_PROPS };
