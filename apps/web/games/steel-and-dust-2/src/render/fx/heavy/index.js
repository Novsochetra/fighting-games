import { ANGKOR_HEAVY_RENDER } from './angkor.js';
import { ANTLER_HEAVY_RENDER } from './antler.js';
import { BLUE_HEAVY_RENDER } from './blue.js';
import { BOKATOR_HEAVY_RENDER } from './bokator.js';
import { BREAKSPIN_HEAVY_RENDER } from './breakspin.js';
import { EMBER_HEAVY_RENDER } from './ember.js';
import { FIREFLY_HEAVY_RENDER } from './firefly.js';
import { MOSS_HEAVY_RENDER } from './moss.js';
import { REDSTORM_HEAVY_RENDER } from './redstorm.js';
import { THUNDERMASTER_HEAVY_RENDER } from './thundermaster.js';
import { BLUETIGER_HEAVY_RENDER } from './bluetiger.js';
import { NIGHTVIPER_HEAVY_RENDER } from './nightviper.js';
import { BLOSSOMRONIN_HEAVY_RENDER } from './blossomronin.js';

export const HEAVY_RENDERS = {
  moss: MOSS_HEAVY_RENDER,
  firefly: FIREFLY_HEAVY_RENDER,
  antler: ANTLER_HEAVY_RENDER,
  blue: BLUE_HEAVY_RENDER,
  ember: EMBER_HEAVY_RENDER,
  bokator: BOKATOR_HEAVY_RENDER,
  angkor: ANGKOR_HEAVY_RENDER,
  breakspin: BREAKSPIN_HEAVY_RENDER,
  redstorm: REDSTORM_HEAVY_RENDER,
  thundermaster: THUNDERMASTER_HEAVY_RENDER,
  bluetiger: BLUETIGER_HEAVY_RENDER,
  nightviper: NIGHTVIPER_HEAVY_RENDER,
  blossomronin: BLOSSOMRONIN_HEAVY_RENDER,
};

// every Shade's own particle kinds, drawn beside the shared ones (particles.js)
export const HEAVY_PARTICLE_DRAWS = Object.assign(
  {},
  ...Object.values(HEAVY_RENDERS).map((render) => render.particles),
);
