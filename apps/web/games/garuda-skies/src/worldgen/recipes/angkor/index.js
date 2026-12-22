import { lightOf } from '../../../data/worlds.js';
import { land } from './ground.js';
import { floating } from './lotus.js';
import { tree } from './plants.js';
import { props } from './props.js';
import { coast, detail, outline, seabed } from './shape.js';

export const angkor = {
  seed: 802,
  sun: lightOf('angkor'),
  droplets: 42000,
  terraces: 0,
  clouds: { chance: 0.3, narrow: 80, wide: 170, crowding: 190 },
  banks: { count: 7, tall: 40 },
  outline,
  detail,
  coast,
  seabed,
  tree,
  land,
  floating,
  props,
};
