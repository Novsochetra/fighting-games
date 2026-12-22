import { VIEW_HEIGHT } from '../../../../src/config.js';

export const WALL_BOXES = {
  blocks: ({ top, bottom }) => ({ top, height: bottom - top }),
  backs: ({ top, bottom }) => ({ top, height: bottom - top }),
  // the air under a hollow's underside, as far down as the screen shows it
  hollows: ({ bottom, floor }) => ({ top: bottom, height: Math.min(floor, VIEW_HEIGHT) - bottom }),
};
