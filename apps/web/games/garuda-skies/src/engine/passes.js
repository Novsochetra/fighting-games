import { MOTE_COUNT } from './limits.js';
import { refill } from './mesh.js';
import { GLINTS_PER_RING, GLINT_RINGS } from './shaders/glint.js';

const WORLD_TEXTURES = [
  'uPeaks',
  'uRelief',
  'uPuffPeaks',
  'uPuffs',
  'uPanorama',
  'uGrain',
  'uPaint',
];
const PLUME_SHRINK = [1, 0.66, 0.4];
const PLUME_REACH = [1, 0.74, 0.46];

export function drawWorld(pen, view) {
  const { gl, uniforms, canvas } = pen;
  const bundle = pen.open('world', view, WORLD_TEXTURES);

  uniforms.triple(bundle, 'uEye', view.eyeInTile);
  uniforms.triple(bundle, 'uShadowSun', view.shadowSun);
  uniforms.pair(bundle, 'uDrift', view.drift);
  uniforms.number(bundle, 'uPixelAngle', (view.lens[1] * 2) / canvas.height);
  uniforms.number(bundle, 'uMist', view.mist);
  uniforms.number(bundle, 'uReflect', view.reflect ? 1 : 0);

  uniforms.whole(bundle, 'uJetCount', view.shadows.count);
  uniforms.quads(bundle, 'uJets', view.shadows.spots);
  uniforms.quads(bundle, 'uJetAxes', view.shadows.axes);
  uniforms.quads(bundle, 'uFlash', view.flash);
  uniforms.whole(bundle, 'uMarkCount', view.marks.count);
  uniforms.quads(bundle, 'uMarks', view.marks.spots);
  uniforms.numbers(bundle, 'uMarkKinds', view.marks.kinds);
  uniforms.whole(bundle, 'uWakeCount', view.wake.count);
  uniforms.quads(bundle, 'uWake', view.wake.spots);

  gl.bindVertexArray(pen.empty);
  gl.drawArrays(gl.TRIANGLES, 0, 3);
}

export function drawProps(pen, view) {
  const { gl, uniforms } = pen;
  const bundle = pen.open('prop', view, ['uGrain']);
  uniforms.triple(bundle, 'uEye', view.eyeInTile);
  uniforms.triple(bundle, 'uShadowSun', view.shadowSun);
  uniforms.triples(bundle, 'uPropRamps', pen.stage.propRamps);

  for (const crowd of pen.stage.crowds) {
    const { numbers, count } = pen.gather(crowd, view);
    if (count) {
      uniforms.number(bundle, 'uSway', crowd.model.sway ?? 0);
      uniforms.number(bundle, 'uReach', crowd.model.reach);
      refill(gl, crowd.mesh, { buffer: crowd.mesh.places, numbers, length: count * 5 });
      gl.drawArraysInstanced(gl.TRIANGLES, 0, crowd.mesh.count, count);
    }
  }
}

export function drawGlints(pen, view) {
  const { gl, uniforms } = pen;
  const bundle = pen.open('glint', view, ['uRelief']);
  uniforms.triple(bundle, 'uEye', view.eyeInTile);
  gl.bindVertexArray(pen.empty);
  gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, GLINTS_PER_RING * GLINT_RINGS);
}

function drawModel(pen, bundle, mesh, model) {
  const { gl, uniforms } = pen;
  uniforms.triple(bundle, 'uOffset', model.offset);
  uniforms.axes(bundle, 'uBody', model.body);
  uniforms.triple(bundle, 'uStretch', model.stretch ?? [1, 1, 1]);
  uniforms.triples(bundle, 'uRamps', model.skin.ramps);
  uniforms.whole(bundle, 'uPattern', model.skin.pattern);
  uniforms.number(bundle, 'uSolid', model.solidity ?? 1);
  uniforms.number(bundle, 'uHeat', model.heat ?? 0);
  uniforms.number(bundle, 'uHit', model.hit ?? 0);
  gl.bindVertexArray(mesh.vertices);
  gl.drawArrays(gl.TRIANGLES, 0, mesh.count);
}

export function drawModels(pen, view) {
  const bundle = pen.open('jet', view, []);
  view.models.forEach((model) => drawModel(pen, bundle, pen.meshes[model.shape], model));

  for (const plume of view.plumes) {
    pen.meshes.plumes.forEach((mesh, layer) => {
      const width = plume.width * PLUME_SHRINK[layer];
      const stretch = [width, width, plume.length * PLUME_REACH[layer]];
      drawModel(pen, bundle, mesh, { ...plume, stretch });
    });
  }
}

export function drawPuffs(pen, view) {
  const { gl, meshes } = pen;
  const { numbers, count } = view.puffs;
  if (count) {
    pen.open('puff', view, ['uGrain']);
    refill(gl, meshes.puffs, { numbers, length: count * 8 });
    gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, count);
  }
}

export function drawRibbons(pen, view) {
  const { gl, meshes } = pen;
  const { numbers, count } = view.ribbons;
  if (count) {
    pen.open('ribbon', view, []);
    refill(gl, meshes.ribbons, { numbers, length: count * 4 });
    gl.drawArrays(gl.LINES, 0, count);
  }
}

export function drawMotes(pen, view) {
  const { gl, uniforms } = pen;
  if (view.motes.crowd > 0) {
    const bundle = pen.open('mote', view, []);
    uniforms.triple(bundle, 'uEye', view.eyeInTile);
    uniforms.triple(bundle, 'uFlow', view.motes.flow);
    uniforms.number(bundle, 'uCrowd', view.motes.crowd);
    gl.bindVertexArray(pen.empty);
    gl.drawArraysInstanced(gl.LINES, 0, 2, MOTE_COUNT);
  }
}

export function finish(pen, view) {
  const { gl, uniforms, stage } = pen;
  gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  gl.disable(gl.DEPTH_TEST);

  const bundle = pen.open('finish', view, ['uScene', 'uMark', 'uMatch', 'uPalette']);
  uniforms.number(bundle, 'uReveal', view.reveal);
  uniforms.quads(bundle, 'uEdge', view.edge);
  uniforms.triple(bundle, 'uInk', stage.ink);
  uniforms.number(bundle, 'uPlain', view.plain ? 1 : 0);
  gl.bindVertexArray(pen.empty);
  gl.drawArrays(gl.TRIANGLES, 0, 3);
}
