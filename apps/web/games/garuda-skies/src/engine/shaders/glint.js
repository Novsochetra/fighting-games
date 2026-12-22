import { SHARED_GLSL } from './shared.js';

export const GLINTS_PER_RING = 576;
export const GLINT_RINGS = 4;

export const GLINT_VERTEX = `${SHARED_GLSL}
  uniform vec3 uEye;
  uniform sampler2D uRelief;
  out float vDepth;

  float pick(vec2 cell, float salt) {
    return fract(sin(dot(mod(cell, 4096.0), vec2(12.9898, 78.233)) + salt) * 43758.5453);
  }

  void main() {
    int ring = gl_InstanceID / ${GLINTS_PER_RING};
    int order = gl_InstanceID % ${GLINTS_PER_RING};
    float cellSize = 42.0 * exp2(float(ring) * 1.2);
    vec2 home = floor(uEye.xz / cellSize + uAxes[2].xz * 9.0);
    vec2 cell = home + vec2(order % 24, order / 24) - 12.0;
    float beat = uTime * (0.32 + pick(cell, 3.0) * 0.3) + pick(cell, 7.0) * 9.0;
    vec2 wander = vec2(pick(cell, floor(beat)), pick(cell, floor(beat) + 5.0));
    vec2 spot = (cell + wander) * cellSize;
    float shore = textureLod(uRelief, spot / TILE + TEXEL_SHIFT, 0.0).g;
    vec3 view = toView(vec3(spot.x - uEye.x, 0.25 - uEye.y, spot.y - uEye.z));
    float swell = sin(fract(beat) * 3.14159);
    float wide = floor(1.0 + swell * (3.0 + pick(cell, 11.0) * 5.0));
    vec4 onScreen = project(view);
    vec2 pixel = floor((onScreen.xy / max(onScreen.w, 0.01) * 0.5 + 0.5) * uSize);
    vec2 corner = vec2(gl_VertexID & 1, gl_VertexID >> 1);
    vec2 place = (pixel + corner * vec2(wide, 1.0)) / uSize * 2.0 - 1.0;
    bool idle = fract(beat) > 0.8 || pick(cell, 21.0) > 0.45;
    bool hidden = shore > -16.0 || view.z < 2.0 || idle;

    vDepth = view.z;
    gl_Position = hidden ? vec4(2.0, 2.0, 2.0, 1.0) : vec4(place, 0.0, 1.0);
  }
`;

export const GLINT_FRAGMENT = `${SHARED_GLSL}
  in float vDepth;
  layout(location = 0) out vec4 outColor;
  layout(location = 1) out vec4 outMark;

  void main() {
    outColor = vec4(GLITTER, 1.0);
    outMark = vec4(0.0);
    gl_FragDepth = packDepth(vDepth * 0.992);
  }
`;
