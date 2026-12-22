import { SHARED_GLSL } from './shared.js';

export const FINISH_FRAGMENT = `${SHARED_GLSL}
  out vec4 outColor;
  uniform sampler2D uScene;
  uniform sampler2D uMark;
  uniform sampler3D uMatch;
  uniform sampler2D uPalette;
  uniform float uReveal;
  uniform vec4 uEdge;
  uniform vec3 uInk;
  uniform float uPlain;

  vec4 markAt(ivec2 pixel) {
    return texelFetch(uMark, clamp(pixel, ivec2(0), ivec2(uSize) - 1), 0);
  }

  vec3 fromPalette(vec3 color, float dither) {
    vec4 match = texelFetch(uMatch, ivec3(clamp(color, 0.0, 1.0) * 39.0 + 0.5), 0);
    float share = smoothstep(0.17, 0.46, match.b) * 0.5;
    float entry = dither < share ? match.g : match.r;

    return texelFetch(uPalette, ivec2(int(entry * 255.0 + 0.5), 0), 0).rgb;
  }

  vec3 tinted(vec3 color, float dither) {
    vec2 away = abs(gl_FragCoord.xy / uSize * 2.0 - 1.0);
    vec2 far = away * away * away;
    float rim = smoothstep(0.42, 1.5, length(far)) * uEdge.a;

    return dither < rim ? uEdge.rgb : color;
  }

  void main() {
    ivec2 pixel = ivec2(gl_FragCoord.xy);
    float dither = bayer(gl_FragCoord.xy);
    vec4 mark = markAt(pixel);
    vec4 left = markAt(pixel + ivec2(-1, 0));
    vec4 right = markAt(pixel + ivec2(1, 0));
    vec4 low = markAt(pixel + ivec2(0, -1));
    vec4 high = markAt(pixel + ivec2(0, 1));
    vec3 color = texelFetch(uScene, pixel, 0).rgb;
    float beside = max(max(left.g, right.g), max(low.g, high.g)) * 32.0;
    bool model = mark.r > 0.5;
    bool flame = mark.b > 0.5;
    bool rim = !model && !flame && max(max(left.r, right.r), max(low.r, high.r)) > 0.5;
    bool seam = model && mark.g * 32.0 < 15.5 && beside > 15.5;

    color = seam ? color * vec3(0.55, 0.52, 0.62) : color;
    color = rim ? uInk : model || flame || uPlain > 0.5 ? color : fromPalette(color, dither);
    outColor = vec4(dither > uReveal ? uInk : tinted(color, dither), 1.0);
  }
`;
