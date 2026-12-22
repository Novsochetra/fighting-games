import { SHARED_GLSL } from './shared.js';

// A model's surface is a material and a part; the part's number is what draws the dark outline.
export const JET_VERTEX = `${SHARED_GLSL}
  layout(location = 0) in vec3 aPosition;
  layout(location = 1) in vec3 aNormal;
  layout(location = 2) in vec2 aSurface;
  uniform vec3 uOffset;
  uniform mat3 uBody;
  uniform vec3 uStretch;
  out vec3 vLocal;
  flat out vec3 vNormal;
  flat out vec2 vSurface;
  out float vDepth;

  void main() {
    vec3 view = toView(uOffset + uBody * (aPosition * uStretch));
    vLocal = aPosition;
    vNormal = uBody * aNormal;
    vSurface = aSurface;
    vDepth = view.z;
    gl_Position = project(view);
  }
`;

const MATERIALS = `
  const int CAMO = 0;
  const int GLOW = 8;
  const int PLUME = 9;

  float pick(vec2 cell) {
    return fract(sin(dot(cell, vec2(41.3, 289.1))) * 4375.5);
  }

  float splinter(vec2 spot) {
    float first = floor((spot.x * 0.86 + spot.y * 0.36) / 2.3);
    float second = floor((spot.y * 0.94 - spot.x * 0.52) / 2.9);
    float third = floor((spot.x * 0.3 + spot.y * 1.1) / 4.3);

    return step(0.56, pick(vec2(first + third * 3.0, second)));
  }

  float bands(vec2 spot) {
    return step(0.62, fract((abs(spot.x) * 0.9 - spot.y) / 5.2));
  }

  float blotches(vec2 spot) {
    float swirl = sin(spot.x * 0.9 + sin(spot.y * 0.7) * 1.6) + sin(spot.y * 1.1 - spot.x * 0.5);

    return step(0.35, swirl);
  }

  float secondPaint(vec3 spot, int pattern) {
    vec2 flatSpot = vec2(spot.x + spot.y * 0.8, spot.z);

    return pattern == 1 ? splinter(flatSpot) : pattern == 2 ? bands(flatSpot)
      : pattern == 3 ? blotches(flatSpot) : 0.0;
  }
`;

export const JET_FRAGMENT = `${SHARED_GLSL}${MATERIALS}
  in vec3 vLocal;
  flat in vec3 vNormal;
  flat in vec2 vSurface;
  in float vDepth;
  layout(location = 0) out vec4 outColor;
  layout(location = 1) out vec4 outMark;
  uniform vec3 uRamps[36];
  uniform int uPattern;
  uniform float uSolid;
  uniform float uHeat;
  uniform float uHit;

  int litTone(vec3 normal) {
    float light = dot(normal, normalize(vec3(uSun.x, 0.55, uSun.z))) * 0.62 + normal.y * 0.26 + 0.3;

    return light > 0.72 ? 2 : light > 0.3 ? 1 : 0;
  }

  int plumeTone(float dither) {
    float along = -vLocal.z;
    vec2 beat = vec2(vLocal.z * 9.0 + uTime * 60.0, uTime * 24.0);
    if (dither < along * 1.35 - 0.42 + pick(floor(beat)) * 0.2) {
      discard;
    }

    return along < 0.3 ? 2 : along < 0.66 ? 1 : 0;
  }

  void main() {
    int material = int(vSurface.x + 0.5);
    float dither = bayer(gl_FragCoord.xy);
    if (dither > uSolid) {
      discard;
    }

    int tone = material >= PLUME ? plumeTone(dither) : litTone(normalize(vNormal));
    if (material == CAMO && secondPaint(vLocal, uPattern) > 0.5) {
      material = 1;
    }

    if (material == GLOW) {
      float pulse = uHeat + 0.05 * sin(uTime * 40.0);
      tone = pulse > 0.55 ? 2 : pulse > 0.2 ? 1 : 0;
    }

    vec3 color = uRamps[material * 3 + tone];
    outColor = vec4(material < GLOW ? mix(color, HIT_WHITE, uHit) : color, 1.0);
    outMark = material >= PLUME ? vec4(0.0, 0.0, 1.0, 1.0) : vec4(1.0, vSurface.y / 32.0, 0.0, 1.0);
    gl_FragDepth = packDepth(vDepth - max(float(material - PLUME), 0.0) * 0.4);
  }
`;
