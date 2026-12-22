import { LOOK_COLORS } from '../look.js';
import { HAZE_GLSL } from './haze.js';
import { LAND_GLSL } from './land.js';
import { MARKS_GLSL } from './marks.js';
import { SHARED_GLSL } from './shared.js';
import { SKY_GLSL } from './sky.js';
import { TRACE_GLSL } from './trace.js';
import { WATER_GLSL } from './water.js';

const CLOUD_GLSL = `
  uniform vec3 uEye;

  float findCloud(vec3 dir, float limit) {
    float lift = uEye.y - CLOUD_BASE;
    float start = 0.0;
    if (lift < 0.0) {
      if (dir.y <= 0.001) {
        return -1.0;
      }

      start = -lift / dir.y;
    }

    if (start > limit) {
      return -1.0;
    }

    vec3 origin = vec3(mod(uEye.x + uDrift.x, TILE), lift, mod(uEye.z + uDrift.y, TILE));
    vec4 span = vec4(start + 0.01, min(limit, 17000.0), 12.0, 420.0);

    return march(uPuffPeaks, uPuffs, origin, dir, span, ivec4(1024, 90, 0, 1));
  }

  vec3 cloudTone(int shade) {
    return uLook[${LOOK_COLORS.indexOf('cloud0')} + clamp(shade, 0, 6)];
  }

  vec3 shadeCloud(vec3 dir, float dist, float dither) {
    vec3 offset = dir * dist;
    vec2 spot = uEye.xz + offset.xz + uDrift;
    float detail = max(0.0, log2(dist * uPixelAngle / 12.0));
    vec2 puff = textureLod(uPuffs, spot / TILE + 0.5 / 1024.0, detail).rg;
    float height = uEye.y + offset.y - CLOUD_BASE;
    float curl = texture(uGrain, spot * 47.0 / TILE + height / 260.0).r - 0.5;
    curl *= 1.0 - smoothstep(700.0, 3600.0, dist) * 0.8;
    float tone = (puff.g + curl * 0.24) * (0.72 + 0.28 * smoothstep(0.0, 90.0, height));
    tone = mix(tone, 0.2 + curl * 0.22, 1.0 - smoothstep(12.0, 16.0, height));
    vec3 color = cloudTone(int(floor(clamp(tone, 0.0, 1.0) * 7.0 + 0.5 + (dither - 0.5) * 0.3)));
    color = mix(color, color * SHADED, jetShadow(offset));

    return mix(color, hazeColor(dir), hazeAmount(dist) * 0.94);
  }
`;

const MAIN_GLSL = `
  const float FAR = 21000.0;

  layout(location = 0) out vec4 outColor;
  layout(location = 1) out vec4 outMark;
  uniform float uMist;

  vec3 shadeGround(vec3 dir, float dist, float dither) {
    vec3 offset = dir * dist;
    vec2 spot = mod(uEye.xz + offset.xz, TILE);
    float height = uEye.y + offset.y;
    bool water = height < 0.08 || dist > FAR;
    vec3 color = water ? shadeWater(offset, dir, spot, dist, dither)
      : shadeLand(offset, spot, height, dist, dither);

    return throughAir(color, dir, vec3(spot.x, height, spot.y), dist);
  }

  void main() {
    vec2 screen = gl_FragCoord.xy / uSize * 2.0 - 1.0;
    vec3 dir = normalize(uAxes * vec3(screen.x * uLens.x, (screen.y + uLens.z) * uLens.y, 1.0));
    float dither = bayer(gl_FragCoord.xy);
    float dist = march(uPeaks, uRelief, uEye, dir, vec4(0.0, FAR, 6.0, 1250.0), ivec4(2048, 170, 0, 0));
    float limit = dist > 0.0 ? dist : FAR * 2.0;
    float depth = 1e6;

    if (dist < 0.0 && dir.y < 0.0) {
      dist = min(uEye.y / -dir.y, 4e5);
    }

    vec3 color = dist > 0.0 ? shadeGround(dir, dist, dither) : skyColor(dir);
    depth = dist > 0.0 ? dist * dot(dir, uAxes[2]) : depth;

    float cloud = findCloud(dir, limit);
    float thinness = mix(110.0, 1000.0, smoothstep(0.55, 0.8, -dir.y));
    if (cloud > 0.0 && dither < cloud / thinness) {
      color = shadeCloud(dir, cloud, dither);
      depth = cloud * dot(dir, uAxes[2]);
    }

    float veil = depth > 9e5 ? 1.0 : 1.0 - exp(-depth / 260.0);
    color = mix(color, mix(MIST_LOW, MIST_HIGH, smoothstep(-0.2, 0.5, dir.y)), uMist * veil);
    outColor = vec4(color, 1.0);
    outMark = vec4(0.0);
    gl_FragDepth = packDepth(depth);
  }
`;

export const WORLD_FRAGMENT = [
  SHARED_GLSL,
  HAZE_GLSL,
  SKY_GLSL,
  TRACE_GLSL,
  MARKS_GLSL,
  LAND_GLSL,
  WATER_GLSL,
  CLOUD_GLSL,
  MAIN_GLSL,
].join('\n');
