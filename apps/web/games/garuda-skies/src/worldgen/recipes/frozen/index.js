import { lightOf } from '../../../data/worlds.js';
import { land } from './ground.js';
import { floating } from './pack.js';
import { tree } from './plants.js';
import { props } from './props.js';
import { coast, detail, outline, seabed } from './shape.js';

export const frozen = {
  seed: 63,
  sun: lightOf('frozen'),
  droplets: 60000,
  terraces: 0.015,
  clouds: { chance: 0.24, narrow: 70, wide: 130, crowding: 150 },
  banks: { count: 8, tall: 46 },
  outline,
  detail,
  coast,
  seabed,
  tree,
  land,
  floating,
  props,
};
