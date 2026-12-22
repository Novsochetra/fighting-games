import { HAZE_GLSL } from './haze.js';
import { SHARED_GLSL } from './shared.js';

export const PROP_VERTEX = `${SHARED_GLSL}
  layout(location = 0) in vec3 aPosition;
  layout(location = 1) in vec3 aNormal;
  layout(location = 2) in vec2 aSurface;
  layout(location = 3) in vec3 aPlace;
  layout(location = 4) in vec2 aTurn;
  uniform float uSway;
  out vec3 vLocal;
  out vec3 vOffset;
  flat out vec3 vNormal;
  flat out vec2 vSurface;
  out float vDepth;

  vec3 turned(vec3 spot) {
    float sine = sin(aTurn.x);
    float cosine = cos(aTurn.x);

    return vec3(spot.x * cosine + spot.z * sine, spot.y, spot.z * cosine - spot.x * sine);
  }

  void main() {
    vec3 spot = turned(aPosition) * aTurn.y;
    float wind = sin(uTime * 1.7 + aPlace.x * 0.05 + aTurn.x) * uSway * spot.y * 0.02;
    vOffset = aPlace + spot + vec3(wind, 0.0, wind * 0.6);
    vec3 view = toView(vOffset);
    vLocal = aPosition;
    vNormal = turned(aNormal);
    vSurface = aSurface;
    vDepth = view.z;
    gl_Position = project(view);
  }
`;

export const PROP_FRAGMENT = `${SHARED_GLSL}${HAZE_GLSL}
  in vec3 vLocal;
  in vec3 vOffset;
  flat in vec3 vNormal;
  flat in vec2 vSurface;
  in float vDepth;
  layout(location = 0) out vec4 outColor;
  layout(location = 1) out vec4 outMark;
  uniform vec3 uPropRamps[45];
  uniform vec3 uEye;
  uniform vec3 uShadowSun;
  uniform float uReach;

  const int FALL = 15;

  vec3 fallingWater(float dither) {
    vec2 run = vec2(vLocal.x * 0.5 + vLocal.z * 0.5, vLocal.y * 0.06 + uTime * 0.32);
    float strands = texture(uGrain, run * vec2(0.09, 0.4)).g;
    if (strands + dither * 0.2 < 0.44) {
      discard;
    }

    return mix(FOAM_SHADE, FOAM, step(0.55, strands));
  }

  void main() {
    int material = int(vSurface.x + 0.5);
    float dither = bayer(gl_FragCoord.xy);
    float dist = length(vOffset);
    if (dither < smoothstep(uReach * 0.82, uReach, dist)) {
      discard;
    }

    vec3 color;
    if (material == FALL) {
      color = fallingWater(dither);
    } else {
      float facing = dot(normalize(vNormal), uShadowSun);
      float light = clamp(facing * 0.75 + vNormal.y * 0.16 + 0.24 + vSurface.y, 0.0, 1.0);
      int tone = int(floor(light * 2.6 + (dither - 0.5) * 0.35));
      color = uPropRamps[material * 3 + clamp(tone, 0, 2)];
    }

    float height = uEye.y + vOffset.y;
    vec3 place = vec3(uEye.x + vOffset.x, height, uEye.z + vOffset.z);
    outColor = vec4(throughAir(color, vOffset / dist, place, dist), 1.0);
    outMark = vec4(0.0);
    gl_FragDepth = packDepth(vDepth);
  }
`;
