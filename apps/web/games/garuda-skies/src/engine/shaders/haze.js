export const HAZE_GLSL = `
  uniform sampler2D uGrain;

  float sunward(vec3 dir) {
    return dot(normalize(dir.xz + vec2(1e-5)), normalize(uSun.xz)) * 0.5 + 0.5;
  }

  vec3 hazeColor(vec3 dir) {
    float toward = sunward(dir);
    vec3 side = mix(HAZE_AWAY, HAZE_SIDE, smoothstep(0.25, 0.78, toward));

    return mix(side, HAZE_SUN, smoothstep(0.74, 1.0, toward));
  }

  float hazeAmount(float dist) {
    float thick = dist / HAZE_REACH;

    return 1.0 - exp(-thick * thick * 1.1 - thick * 0.22);
  }

  float groundMist(vec2 spot, float height, float dist) {
    if (GROUND_MIST <= 0.0) {
      return 0.0;
    }

    float slow = texture(uGrain, spot * 3.0 / TILE + uTime * 0.0007).b;
    float wisps = texture(uGrain, spot * 9.0 / TILE - uTime * 0.0011).r;
    float patches = smoothstep(0.40, 0.66, slow * 0.6 + wisps * 0.4);
    float low = 1.0 - smoothstep(MIST_TOP * 0.25, MIST_TOP, height);

    return GROUND_MIST * patches * low * smoothstep(300.0, 1900.0, dist);
  }

  vec3 throughAir(vec3 color, vec3 dir, vec3 place, float dist) {
    color = mix(color, mix(MIST_LOW, MIST_HIGH, sunward(dir)), groundMist(place.xz, place.y, dist));

    return mix(color, hazeColor(dir), hazeAmount(dist));
  }
`;
