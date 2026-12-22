import { AIRCRAFT_MODELS } from '../models/aircraft/index.js';
import { buildMissile } from '../models/missile.js';
import { buildPlume } from '../models/plume.js';
import { PUFF_LIMIT, RIBBON_LIMIT } from './limits.js';
import { createMesh } from './mesh.js';
import { compileProgram } from './program.js';
import { FINISH_FRAGMENT } from './shaders/finish.js';
import { GLINT_FRAGMENT, GLINT_VERTEX } from './shaders/glint.js';
import { JET_FRAGMENT, JET_VERTEX } from './shaders/jet.js';
import { MOTE_FRAGMENT, MOTE_VERTEX, RIBBON_FRAGMENT, RIBBON_VERTEX } from './shaders/lines.js';
import { PROP_FRAGMENT, PROP_VERTEX } from './shaders/prop.js';
import { PUFF_FRAGMENT, PUFF_VERTEX } from './shaders/puff.js';
import { COVER_VERTEX } from './shaders/shared.js';
import { WORLD_FRAGMENT } from './shaders/world.js';

const SOLID = { sizes: [3, 3, 2] };

export const createPrograms = (gl) => ({
  world: compileProgram(gl, COVER_VERTEX, WORLD_FRAGMENT),
  prop: compileProgram(gl, PROP_VERTEX, PROP_FRAGMENT),
  jet: compileProgram(gl, JET_VERTEX, JET_FRAGMENT),
  puff: compileProgram(gl, PUFF_VERTEX, PUFF_FRAGMENT),
  ribbon: compileProgram(gl, RIBBON_VERTEX, RIBBON_FRAGMENT),
  glint: compileProgram(gl, GLINT_VERTEX, GLINT_FRAGMENT),
  mote: compileProgram(gl, MOTE_VERTEX, MOTE_FRAGMENT),
  finish: compileProgram(gl, COVER_VERTEX, FINISH_FRAGMENT),
});

export function createMeshes(gl) {
  const aircraft = Object.entries(AIRCRAFT_MODELS).map(([id, { build }]) => [
    id,
    createMesh(gl, build(), SOLID),
  ]);
  const puffs = new Float32Array(PUFF_LIMIT * 8);
  const ribbons = new Float32Array(RIBBON_LIMIT * 4);

  return {
    ...Object.fromEntries(aircraft),
    missile: createMesh(gl, buildMissile(), SOLID),
    plumes: [0, 1, 2].map((layer) => createMesh(gl, buildPlume(layer), SOLID)),
    puffs: createMesh(gl, puffs, { sizes: [4, 4], dynamic: true, perInstance: true }),
    ribbons: createMesh(gl, ribbons, { sizes: [4], dynamic: true }),
  };
}
