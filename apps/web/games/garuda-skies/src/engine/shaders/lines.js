import { SHARED_GLSL } from './shared.js';

// Wingtip trails fade from 1 to 0; a tracer round is marked by a strength above 1.
export const RIBBON_VERTEX = `${SHARED_GLSL}
  layout(location = 0) in vec4 aSpot;
  out float vFade;
  out float vDepth;

  void main() {
    vec3 view = toView(aSpot.xyz);
    vFade = aSpot.w;
    vDepth = view.z;
    gl_Position = project(view);
  }
`;

export const RIBBON_FRAGMENT = `${SHARED_GLSL}
  in float vFade;
  in float vDepth;
  layout(location = 0) out vec4 outColor;
  layout(location = 1) out vec4 outMark;

  void main() {
    // Not the 4x4 pattern: along a diagonal it is all on or all off, and a whole trail would vanish.
    float gap = mod(floor(gl_FragCoord.x) + floor(gl_FragCoord.y) * 2.0, 5.0) / 5.0;
    if (gap >= vFade) {
      discard;
    }

    outColor = vec4(vFade > 1.5 ? TRACER_GOLD : TRAIL_WHITE, 1.0);
    outMark = vec4(0.0);
    gl_FragDepth = packDepth(vDepth);
  }
`;

// Specks that hang in the air round the camera (snow, spray, pollen) and draw out into streaks as it
// passes them: with nothing near, speed cannot be seen.
export const MOTE_VERTEX = `${SHARED_GLSL}
  uniform vec3 uEye;
  uniform vec3 uFlow;
  uniform float uCrowd;
  out float vFade;
  out float vDepth;

  const float BOX = 90.0;

  float pick(float index, float salt) {
    return fract(sin(index * 12.9898 + salt * 78.233) * 43758.5453);
  }

  void main() {
    float index = float(gl_InstanceID);
    vec3 home = vec3(pick(index, 1.0), pick(index, 2.0), pick(index, 3.0)) * BOX;
    home += vec3(uTime * (pick(index, 4.0) - 0.3) * 3.0, -uTime * 1.6, uTime * pick(index, 5.0) * 2.0);
    vec3 offset = mod(home - uEye, BOX) - BOX * 0.5;
    vec3 view = toView(offset - uFlow * float(gl_VertexID));
    bool hidden = view.z < 5.0 || pick(index, 6.0) > uCrowd;

    vFade = 1.0 - smoothstep(20.0, BOX * 0.5, length(offset));
    vDepth = view.z;
    gl_Position = hidden ? vec4(2.0, 2.0, 2.0, 1.0) : project(view);
  }
`;

export const MOTE_FRAGMENT = `${SHARED_GLSL}
  in float vFade;
  in float vDepth;
  layout(location = 0) out vec4 outColor;
  layout(location = 1) out vec4 outMark;

  void main() {
    if (bayer(gl_FragCoord.xy) > vFade) {
      discard;
    }

    outColor = vec4(MOTE, 1.0);
    outMark = vec4(0.0);
    gl_FragDepth = packDepth(vDepth);
  }
`;
