import { AIRCRAFT_SKINS } from '../../src/art/aircraft.js';
import { WORLD_ART } from '../../src/art/worlds/index.js';
import { CELL, GRID } from '../../src/config.js';
import { worldOf } from '../../src/data/worlds.js';
import { createRenderer } from '../../src/engine/renderer.js';
import { createView, eyeInTile, lensOf } from '../../src/engine/view.js';
import { axesFrom, place } from '../../src/lib/axes.js';
import { DEGREE } from '../../src/lib/scalar.js';
import { AIRCRAFT_MODELS } from '../../src/models/aircraft/index.js';
import { buildWorld } from '../../src/worldgen/build-world.js';

const canvas = document.getElementById('world');
const status = document.getElementById('status');
const id = new URLSearchParams(location.search).get('world') ?? 'tropical';
const renderer = createRenderer(canvas);

function modelsFor(jet, axes) {
  const body = axesFrom(jet.heading * DEGREE, jet.pitch * DEGREE, jet.bank * DEGREE);
  const offset = place(axes, jet.at);
  const skin = AIRCRAFT_SKINS[jet.id];
  const plumes = AIRCRAFT_MODELS[jet.id].plumes.map((plume) => ({
    skin,
    body,
    offset: place(body, [plume.x, plume.y, plume.place]).map((value, i) => value + offset[i]),
    width: plume.radius,
    length: jet.flame,
  }));

  return { models: [{ shape: jet.id, skin, body, offset, heat: jet.flame / 6 }], plumes };
}

function look(options) {
  const { x, y, z, heading, pitch = 0, bank = 0, view = 60, shift = 0, time = 5, jet } = options;
  const axes = options.top
    ? [
        [1, 0, 0],
        [0, 0, 1],
        [0, -1, 0],
      ]
    : axesFrom(heading * DEGREE, pitch * DEGREE, bank * DEGREE);
  const lens = lensOf({ tall: Math.tan((view * DEGREE) / 2), shift }, canvas);
  const eye = [x, y, z];

  renderer.draw({
    ...createView(id),
    axes,
    lens,
    eye,
    eyeInTile: eyeInTile(eye),
    time,
    plain: options.plain ?? false,
    ...(jet && modelsFor(jet, axes)),
  });
}

async function start() {
  const started = performance.now();
  const art = WORLD_ART[id];
  const world = await buildWorld({
    world: id,
    colors: art.palette,

    report: (share) => {
      status.textContent = `${Math.round(share * 100)}%`;
    },
  });

  renderer.setWorld(world, art);
  renderer.resize(604, 340);
  status.textContent = '';
  const { start: home, sun } = worldOf(id);
  window.lab = {
    look,
    world,
    renderer,
    canvas,
    sunAzimuth: sun.azimuth,
    seconds: (performance.now() - started) / 1000,

    heightAt: (x, y) => {
      const cell = (value) => Math.floor(value / CELL) & (GRID - 1);

      return world.land.solid[cell(y) * GRID + cell(x)];
    },

    fixedColors: [
      art.ink,
      ...Object.entries(art.look.colors)
        .filter(([name]) => /water\d|cloud\d|foam|glitter|sunDisc|sunRim/.test(name))
        .map(([, color]) => color.map((value) => value * 255)),
    ],
  };
  look(home);
}

start().catch((error) => {
  status.textContent = String(error.stack);
  throw error;
});
