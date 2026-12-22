import { PROP_LIMIT } from './limits.js';
import { packLook } from './look.js';
import { createCrowd } from './mesh.js';
import {
  drawGlints,
  drawModels,
  drawMotes,
  drawProps,
  drawPuffs,
  drawRibbons,
  drawWorld,
  finish,
} from './passes.js';
import { createMeshes, createPrograms } from './create-parts.js';
import { createUniforms } from './program.js';
import { createGatherer, groupProps } from './prop-crowds.js';
import { createTarget } from './target.js';
import { uploadWorld } from './upload-world.js';

const CONTEXT = {
  alpha: false,
  antialias: false,
  depth: false,
  powerPreference: 'high-performance',
};

const toUnit = (color) => color.map((value) => value / 255);

function openContext(canvas) {
  const gl = canvas.getContext('webgl2', CONTEXT);
  if (!gl) {
    throw new Error('This browser has no WebGL2.');
  }

  return gl;
}

function createPen(canvas) {
  const gl = openContext(canvas);
  const uniforms = createUniforms(gl);
  const programs = createPrograms(gl);
  const pen = {
    gl,
    canvas,
    uniforms,
    meshes: createMeshes(gl),
    empty: gl.createVertexArray(),
    gather: createGatherer(),
    target: null,
    stage: null,
  };

  const bind = (bundle, names) =>
    names.forEach((name, i) => {
      gl.activeTexture(gl.TEXTURE0 + i);
      const texture = pen.stage.textures[name] ?? pen.target.textures[name];
      gl.bindTexture(name === 'uMatch' ? gl.TEXTURE_3D : gl.TEXTURE_2D, texture);
      uniforms.whole(bundle, name, i);
    });

  pen.open = (name, view, textures) => {
    const bundle = programs[name];
    gl.useProgram(bundle.program);
    uniforms.axes(bundle, 'uAxes', view.axes);
    uniforms.triple(bundle, 'uLens', view.lens);
    uniforms.pair(bundle, 'uSize', [canvas.width, canvas.height]);
    uniforms.triple(bundle, 'uSun', view.sun);
    uniforms.number(bundle, 'uTime', view.time);
    uniforms.triples(bundle, 'uLook', pen.stage.look.colors);
    uniforms.numbers(bundle, 'uKnobs', pen.stage.look.numbers);
    bind(bundle, textures);

    return bundle;
  };

  return pen;
}

function dressStage(gl, world, art) {
  const crowds = groupProps(world.land.props).map((group) => ({
    ...group,
    mesh: createCrowd(gl, group.model.build(), PROP_LIMIT),
  }));

  return {
    crowds,
    look: packLook(art.look),
    ink: toUnit(art.ink),
    propRamps: new Float32Array(art.propRamps.flat(2).map((value) => value / 255)),
    textures: uploadWorld(gl, world, art.palette),
  };
}

function clearStage(gl, stage) {
  Object.values(stage.textures).forEach((texture) => gl.deleteTexture(texture));
  for (const { mesh } of stage.crowds) {
    gl.deleteBuffer(mesh.buffer);
    gl.deleteBuffer(mesh.places);
    gl.deleteVertexArray(mesh.vertices);
  }
}

function drawFrame(pen, view) {
  const { gl, canvas, target } = pen;
  gl.bindFramebuffer(gl.FRAMEBUFFER, target.frame);
  gl.viewport(0, 0, canvas.width, canvas.height);
  gl.enable(gl.DEPTH_TEST);
  gl.depthFunc(gl.ALWAYS);
  drawWorld(pen, view);

  gl.depthFunc(gl.LESS);
  drawProps(pen, view);
  drawGlints(pen, view);
  drawModels(pen, view);
  drawRibbons(pen, view);
  drawPuffs(pen, view);
  drawMotes(pen, view);

  finish(pen, view);
}

export function createRenderer(canvas) {
  const pen = createPen(canvas);
  const { gl } = pen;

  return {
    gl,

    setWorld: (world, art) => {
      const last = pen.stage;
      pen.stage = dressStage(gl, world, art);
      if (last) {
        clearStage(gl, last);
      }
    },

    resize: (width, height) => {
      pen.target?.release();
      canvas.width = width;
      canvas.height = height;
      pen.target = createTarget(gl, width, height);
    },

    draw: (view) => drawFrame(pen, view),
  };
}
