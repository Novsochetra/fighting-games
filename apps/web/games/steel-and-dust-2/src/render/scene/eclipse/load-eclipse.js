import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';

// a road whose sun is eaten as the heroes walk (`eclipse` in its backdrop) keeps what its light is drawn from
// between frames: the pictures made of it, the lamps' pools cut to the stone and the lit edges of the stone
export const loadEclipse = ({ createCanvas }, { eclipse }) =>
  eclipse
    ? {
        ...eclipse,
        createCanvas,
        baked: new Map(),
        cut: new WeakMap(),
        rims: new WeakMap(),
        map: createCanvas(VIEW_WIDTH, VIEW_HEIGHT),
      }
    : null;
