import { installPlayStart, testPlayPorts } from '../../../packages/map-editor/src/play-start.js';
import { createClock, ticksDue } from './boot/frame-clock.js';
import { installInput } from './boot/install-input.js';
import { startIndex } from './boot/start-map.js';
import { MAPS } from './data/maps/index.js';
import { drawWorld } from './render/draw-world.js';
import { createWorld } from './sim/create-world.js';
import { step } from './sim/step.js';

const GAME = 'map-sandbox';
const TICK_MS = 1000 / 60;

const start = installPlayStart(window, {
  game: GAME,
  spotNow: () => ({ map: world.index, x: world.hero.x }),
});
const io = start ? testPlayPorts(window.localStorage, GAME) : {};
const newWorld = () => {
  const index = startIndex(MAPS, start);

  return createWorld(MAPS[index], { index, startX: start?.x, io });
};
let world = newWorld();

const input = installInput(window, {
  restart: () => {
    world = newWorld();
  },
});

const context = document.getElementById('view').getContext('2d');
const clock = createClock(performance.now());
function frame(now) {
  for (let i = ticksDue(clock, now, TICK_MS); i > 0; i--) {
    step(world, input);
  }

  drawWorld(context, world);
  requestAnimationFrame(frame);
}

requestAnimationFrame(frame);
