import { SHARED_GLSL } from './shared.js';

export const PUFF_VERTEX = `${SHARED_GLSL}
  layout(location = 0) in vec4 aSpot;
  layout(location = 1) in vec4 aLook;
  out vec2 vCorner;
  flat out vec4 vLook;
  flat out float vRadius;
  flat out float vDepth;

  void main() {
    vec2 corner = vec2(gl_VertexID & 1, gl_VertexID >> 1) * 2.0 - 1.0;
    vec3 view = toView(aSpot.xyz);
    float pixel = view.z * uLens.y * 2.0 / uSize.y;
    float radius = max(aSpot.w, pixel * 0.62);
    vCorner = corner;
    vLook = aLook;
    vRadius = radius;
    vDepth = view.z;
    vec4 place = project(view + vec3(corner * radius * 1.12, 0.0));
    gl_Position = view.z < 0.6 ? vec4(2.0, 2.0, 2.0, 1.0) : place;
  }
`;

const TONES = `
  const int FIRE = 1;
  const int SOOT = 2;
  const int SPRAY = 3;
  const int SPARK = 4;
  const int FLASH = 5;
  const int RING = 6;

  vec3 steps4(float tone, vec3 cuts, vec3 first, vec3 second, vec3 third, vec3 last) {
    return tone > cuts.x ? first : tone > cuts.y ? second : tone > cuts.z ? third : last;
  }

  vec3 smokeTone(float tone) {
    return steps4(tone, vec3(0.72, 0.5, 0.3), SMOKE_LIT, SMOKE_PALE, SMOKE_DIM, SMOKE_DARK);
  }

  vec3 fireTone(float tone, float age) {
    float heat = tone * 0.75 + 0.62 - age * 1.35;
    if (heat < 0.22) {
      return heat > 0.02 ? FLAME_ASH : FLAME_CHAR;
    }

    return steps4(heat, vec3(0.92, 0.68, 0.44), FLAME_WHITE, FLAME_YELLOW, FLAME_ORANGE,
      FLAME_RED);
  }

  vec3 sootTone(float tone, float age) {
    float glow = (1.0 - smoothstep(0.0, 0.24, age)) * (1.0 - tone);
    vec3 color = steps4(tone, vec3(0.7, 0.46, 0.26), SOOT_PALE, SOOT_DIM, SOOT_DARK,
      SOOT_BLACK);

    return glow > 0.42 ? SOOT_GLOW : color;
  }

  vec3 sprayTone(float tone) {
    return tone > 0.6 ? FOAM : tone > 0.36 ? mix(FOAM, FOAM_SHADE, 0.5) : FOAM_SHADE;
  }
`;

export const PUFF_FRAGMENT = `${SHARED_GLSL}${TONES}
  in vec2 vCorner;
  flat in vec4 vLook;
  flat in float vRadius;
  flat in float vDepth;
  layout(location = 0) out vec4 outColor;
  layout(location = 1) out vec4 outMark;
  uniform sampler2D uGrain;

  bool isGone(int kind, float reach, float dither) {
    float age = vLook.y;
    // Smoke thins out round the eye, or a jet that flies through it sees one flat colour.
    float nearby = smoothstep(4.0 + vRadius * 0.5, 26.0 + vRadius * 1.8, vDepth);
    if (kind == RING) {
      return reach > 1.0 || reach < 0.80 + age * 0.12 || dither < age * age;
    }

    float gone = kind == FLASH ? 0.0 : smoothstep(0.42, 1.0, age);

    return reach > 1.0 || dither < gone || dither > nearby * vLook.w;
  }

  void main() {
    int kind = int(vLook.x + 0.5);
    float age = vLook.y;
    float dither = bayer(gl_FragCoord.xy);
    float lump = texture(uGrain, vCorner * 0.055 + vLook.z * vec2(7.3, 3.1)).r - 0.5;
    bool crisp = kind == SPARK || kind == RING;
    float reach = length(vCorner) * 1.12 + (crisp ? 0.0 : lump * 0.62);
    if (isGone(kind, reach, dither)) {
      discard;
    }

    float bulge = sqrt(max(0.0, 1.0 - reach * reach));
    vec3 normal = normalize(uAxes * vec3(vCorner, -bulge * 0.9));
    float tone = dot(normal, normalize(vec3(uSun.x, 0.5, uSun.z))) * 0.46 + 0.52 + lump * 0.5;
    tone += (dither - 0.5) * 0.1;

    vec3 color = smokeTone(tone);
    color = kind == FIRE ? fireTone(bulge + lump * 0.5, age) : color;
    color = kind == SOOT ? sootTone(tone, age) : color;
    color = kind == SPRAY ? sprayTone(tone) : color;
    color = kind == SPARK ? mix(SPARK_HOT, SPARK_COLD, step(0.45, age)) : color;
    color = kind == FLASH || kind == RING ? FLASH_WHITE : color;
    outColor = vec4(color, 1.0);
    outMark = vec4(0.0);
    gl_FragDepth = packDepth(max(0.3, vDepth - (kind == RING ? 0.0 : bulge * vRadius)));
  }
`;
