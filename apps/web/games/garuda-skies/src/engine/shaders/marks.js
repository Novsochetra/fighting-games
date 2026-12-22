export const MARKS_GLSL = `
  uniform vec4 uMarks[14];
  uniform float uMarkKinds[14];
  uniform int uMarkCount;
  uniform vec4 uWake[24];
  uniform int uWakeCount;
  uniform vec4 uJets[4];
  uniform vec4 uJetAxes[4];
  uniform int uJetCount;
  uniform vec4 uFlash;

  float jetOutline(vec2 spot) {
    spot.x = abs(spot.x);
    float nose = mix(1.9, 0.3, smoothstep(0.0, 10.0, spot.y));
    float body = max(spot.x - nose, max(spot.y - 10.0, -8.5 - spot.y));
    float wing = max(max(spot.x - 6.4, spot.y - 2.2 + (spot.x - 1.8) * 1.17), -4.9 - spot.y);

    return min(body, wing);
  }

  float jetShadow(vec3 offset) {
    vec3 slant = normalize(vec3(uSun.x * 0.42, 1.0, uSun.z * 0.42));

    for (int i = 0; i < uJetCount; i++) {
      float drop = uJets[i].y - offset.y;
      vec2 gap = offset.xz + slant.xz / slant.y * drop - uJets[i].xz;
      if (drop < 0.0 || drop > 1600.0 || dot(gap, gap) > 900.0) {
        continue;
      }

      vec4 axes = uJetAxes[i];
      float across = dot(gap, axes.xy) / max(dot(axes.xy, axes.xy), 0.08);
      if (jetOutline(vec2(across, dot(gap, axes.zw)) / (1.0 + drop * 0.0011)) <= 0.0) {
        return 1.0;
      }
    }

    return 0.0;
  }

  float flashLight(vec3 offset) {
    vec3 gap = offset - uFlash.xyz;

    return uFlash.w / (1.0 + dot(gap, gap) / 26000.0);
  }

  vec3 burn(vec3 color, vec4 mark, float inside, vec2 spot, float dither) {
    float fade = 1.0 - smoothstep(26.0, 40.0, mark.w);
    float burnt = (1.0 - smoothstep(0.62, 1.0, inside)) * fade;
    color = mix(color, SCORCH, step(dither, burnt) * 0.86);
    float ember = texture(uGrain, spot * 256.0 / TILE + uTime * 0.006).a;
    float glow = (1.0 - smoothstep(2.0, 19.0, mark.w)) * (1.0 - smoothstep(0.2, 0.85, inside));
    float pulse = 0.5 + 0.5 * sin(uTime * 3.0 + ember * 40.0);
    vec3 hot = mix(EMBER_COLD, EMBER_HOT, pulse);

    return mix(color, hot, step(1.0 - glow * 0.42, ember));
  }

  vec3 scorch(vec3 color, vec2 offset, vec2 spot, float dither) {
    for (int i = 0; i < uMarkCount; i++) {
      vec4 mark = uMarks[i];
      float reach = length(offset - mark.xy);
      if (reach > 420.0) {
        continue;
      }

      if (uMarkKinds[i] < 0.5) {
        float ragged = (texture(uGrain, spot * 64.0 / TILE).r - 0.5) * 1.1;
        color = burn(color, mark, reach / mark.z + ragged, spot, dither);
      }

      float front = 34.0 + mark.w * 250.0;
      float ring = 1.0 - smoothstep(0.35, 1.0, abs(reach - front) / (14.0 + mark.w * 34.0));
      ring *= 1.0 - smoothstep(0.3, 1.15, mark.w);
      color = mix(color, SHOCK_WHITE, step(dither, ring * 0.9));
    }

    return color;
  }

  float splashFoam(vec2 offset, float lace) {
    float foam = 0.0;

    for (int i = 0; i < uMarkCount; i++) {
      vec4 mark = uMarks[i];
      float reach = length(offset - mark.xy) + (lace - 0.5) * 34.0;
      if (uMarkKinds[i] > 0.5 && reach < 420.0) {
        float fade = 1.0 - smoothstep(3.0, 15.0, mark.w);
        float patchy = (1.0 - smoothstep(0.5, 1.15, reach / (mark.z * (0.7 + mark.w * 0.06)))) * fade;
        float ripple = 1.0 - smoothstep(0.0, 6.0 + mark.w, abs(reach - mark.w * 24.0 - 18.0));
        ripple *= 1.0 - smoothstep(1.5, 6.5, mark.w);
        foam = max(foam, max(patchy * (0.15 + lace * 1.2), ripple * (0.1 + lace)));
      }
    }

    return foam;
  }

  float wakeFoam(vec2 offset, float lace) {
    float foam = 0.0;

    for (int i = 0; i + 1 < uWakeCount; i++) {
      vec4 near = uWake[i];
      vec4 next = uWake[i + 1];
      vec2 along = next.xy - near.xy;
      float ratio = clamp(dot(offset - near.xy, along) / max(dot(along, along), 0.01), 0.0, 1.0);
      float reach = length(offset - near.xy - along * ratio);
      float age = mix(near.z, next.z, ratio);
      float strength = min(near.w, next.w) * (1.0 - smoothstep(2.0, 6.5, age));
      float edge = 1.0 - smoothstep(0.7, 2.2 + age * 1.2, abs(reach - 1.6 - age * 6.5));
      float churn = 1.0 - smoothstep(0.0, 2.6 + age * 1.6, reach);
      foam = max(foam, strength * max(edge, churn * 0.9) * (0.45 + lace * 0.8));
    }

    return foam;
  }

  float brokenFoam(vec2 offset, vec2 spot) {
    float lace = texture(uGrain, spot * 176.0 / TILE + uTime * 0.01).r;

    return max(splashFoam(offset, lace), wakeFoam(offset, lace));
  }
`;
