import { TILE } from '../../config.js';
import { EFFECT_COLORS } from '../../art/effects.js';
import { LOOK_GLSL, toWord } from '../look.js';

const EFFECTS_GLSL = Object.entries(EFFECT_COLORS)
  .map(([name, color]) => {
    const parts = color.map((part) => part.toFixed(4)).join(', ');

    return `const vec3 ${toWord(name)} = vec3(${parts});`;
  })
  .join('\n  ');

export const SHARED_GLSL = `#version 300 es
  precision highp float;
  precision highp int;
  precision highp sampler2D;
  precision highp sampler3D;

  const float TILE = ${TILE.toFixed(1)};
  const float TEXEL_SHIFT = 0.5 / 2048.0;
  const int THRESHOLDS[16] = int[16](0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5);

  uniform mat3 uAxes;
  uniform vec3 uLens;
  uniform vec2 uSize;
  uniform vec3 uSun;
  uniform float uTime;
  ${LOOK_GLSL}
  ${EFFECTS_GLSL}

  float bayer(vec2 pixel) {
    ivec2 cell = ivec2(pixel) & 3;

    return (float(THRESHOLDS[cell.y * 4 + cell.x]) + 0.5) / 16.0;
  }

  float packDepth(float viewDepth) {
    return clamp(log2(max(viewDepth, 0.0) * 2.0 + 1.0) / 16.0, 0.0, 1.0);
  }

  vec3 toView(vec3 offset) {
    return offset * uAxes;
  }

  vec4 project(vec3 view) {
    return vec4(view.x / uLens.x, view.y / uLens.y - uLens.z * view.z, 0.0, view.z);
  }
`;

export const COVER_VERTEX = `${SHARED_GLSL}
  void main() {
    vec2 corner = vec2(gl_VertexID == 1 ? 3.0 : -1.0, gl_VertexID == 2 ? 3.0 : -1.0);
    gl_Position = vec4(corner, 0.0, 1.0);
  }
`;
