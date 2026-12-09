import { GROUND_Y, VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { MAP_KINDS } from './map-kinds.js';
import { MAP_RULES } from './map-rules.js';

const playAddress = ({ index }, x) => `../../index.html?map-start=${index}:${x}`;

export const MAP_KIT = {
  ...MAP_RULES,
  world: { height: VIEW_HEIGHT, baseline: GROUND_Y },
  screen: { width: VIEW_WIDTH, height: VIEW_HEIGHT },
  kinds: MAP_KINDS,
  playAddress,
};
