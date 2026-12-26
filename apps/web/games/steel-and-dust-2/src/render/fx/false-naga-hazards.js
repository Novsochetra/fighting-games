import { drawColumnBefore, drawColumnMark } from './false-naga-column.js';
import { drawDrone, drawDroneMark } from './false-naga-drone.js';
import { drawShot, drawShotMark } from './false-naga-shot.js';
import { drawFalseNagaSlab, drawSocket } from './false-naga-slabs.js';
import { drawFalseNagaWave } from './false-naga-wave.js';

const nothing = () => {};

export const FALSE_NAGA_DRAWERS = {
  falseNagaWave: drawFalseNagaWave,
  falseNagaShot: drawShot,
  falseNagaDrone: drawDrone,
  falseNagaColumn: drawColumnBefore,
  falseNagaSlab: nothing,
  falseNagaSocket: nothing,
  // behind the paving, as the snake is (render/fighters/false-naga.js)
  falseNagaChest: nothing,
};

export const FALSE_NAGA_MARKS = {
  falseNagaShot: drawShotMark,
  falseNagaDrone: drawDroneMark,
  falseNagaColumn: drawColumnMark,
  // under the clear water of the pool, as the fighters are
  falseNagaSlab: drawFalseNagaSlab,
  falseNagaSocket: drawSocket,
};
