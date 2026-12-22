import { lightOf } from '../../../data/worlds.js';
import { floating, land } from './ground.js';
import { tree } from './plants.js';
import { props } from './props.js';
import { coast, detail, outline, seabed } from './shape.js';

export const tropical = {
  seed: 51,
  sun: lightOf('tropical'),
  droplets: 60000,
  terraces: 0.03,
  clouds: { chance: 0.42, narrow: 90, wide: 190, crowding: 200 },
  banks: { count: 9, tall: 62 },
  outline,
  detail,
  coast,
  seabed,
  tree,
  land,
  floating,
  props,
};
