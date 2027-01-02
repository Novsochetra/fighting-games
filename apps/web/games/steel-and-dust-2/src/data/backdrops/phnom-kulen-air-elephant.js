import { perchesOn } from './phnom-kulen-scene-make.js';

const LEFT = -296;
const fx = (name) => `pk2-elephant-${name}`;

const [DEER, EATS, PEAHEN] = ['deer', 'deer-eats', 'peahen'].map(fx);
const [DOG, BLOSSOMS] = ['dog-sleeps', 'blossoms'].map(fx);
const WINGS = [fx('butterfly'), fx('butterfly-shut')];

// the late light lies in the haze between the trees
export const HONEY_HAZE = [
  { kind: 'mist', y: 124, height: 72, drift: 0.28, strength: 1.3, color: 'honey' },
  { kind: 'mist', y: 84, height: 112, drift: 0.22, strength: 0.6, color: 'honey' },
];

const ANIMALS = [
  { x: 251, foot: 106, frames: [PEAHEN] },
  { x: 620, foot: 178, frames: [DEER, DEER, DEER, EATS, EATS], period: 110 },
  { x: 890, foot: 186, frames: [EATS, EATS, EATS, DEER], period: 130 },
  { x: 762, foot: 130, frames: [DOG] },
];

// they lie before the feet of whoever goes by under the tree
const ON_THE_GROUND = [{ x: 867, foot: 188, frames: [BLOSSOMS] }];

export const ELEPHANT_AIR = [
  { kind: 'bcPerch', plane: 'road', perches: perchesOn(LEFT, ANIMALS) },
  { kind: 'loops', plane: 'front', loops: perchesOn(LEFT, ON_THE_GROUND) },
  {
    ...{ kind: 'butterflies', plane: 'front', frames: [WINGS] },
    ...{ count: 3, drift: 1, top: 44, bottom: 150 },
  },
  {
    ...{ kind: 'leaves', plane: 'back', shapes: 'petals', color: 'petals' },
    ...{ count: 9, drift: 1, wind: 0.16 },
  },
  {
    ...{ kind: 'motes', plane: 'front', color: 'honey' },
    ...{ count: 14, drift: 0.95, top: 50, bottom: 178 },
  },
];

export const ELEPHANT_FX = [DEER, EATS, PEAHEN, DOG, BLOSSOMS, ...WINGS];
