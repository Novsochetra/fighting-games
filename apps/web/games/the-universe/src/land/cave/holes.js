import * as THREE from '../../vendor/three/three.module.min.js';
import { MOST_CAVES, MOST_MOUTH_TUBES } from './cave-shape.js';

const many = (count) => Array.from({ length: count }, () => new THREE.Vector4());

export const holeUniforms = () => ({
  uCaveBall: { value: many(MOST_CAVES) },
  uTubeFrom: { value: many(MOST_MOUTH_TUBES) },
  uTubeWay: { value: many(MOST_MOUTH_TUBES) },
  uTubeUp: { value: many(MOST_MOUTH_TUBES) },
  uTubeEnds: { value: new Int32Array(MOST_CAVES) },
  uCaveNoise: { value: 0 },
});

export function cutHoles(uniforms, plans) {
  const tubes = plans.flatMap(({ surface }) => surface).slice(0, MOST_MOUTH_TUBES);
  let end = 0;
  uniforms.uTubeEnds.value.forEach((_, i, ends) => {
    end = Math.min(MOST_MOUTH_TUBES, end + (plans[i]?.surface.length ?? 0));
    ends[i] = end;
  });
  uniforms.uCaveNoise.value = plans[0]?.noise ?? 0;

  uniforms.uCaveBall.value.forEach((ball, i) => {
    ball.set(...(plans[i]?.middle ?? [0, 0, 0]), plans[i]?.reach ?? 0);
  });
  tubes.forEach(({ from, way, up, wide, wideEnd, floor }, i) => {
    uniforms.uTubeFrom.value[i].set(...from, wide);
    uniforms.uTubeWay.value[i].set(...way, wideEnd);
    uniforms.uTubeUp.value[i].set(...up, floor);
  });
}
