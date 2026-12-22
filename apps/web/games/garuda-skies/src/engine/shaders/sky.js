export const SKY_GLSL = `
  uniform sampler2D uPanorama;

  vec3 skyWash(vec3 dir) {
    float toward = sunward(dir);
    float lift = max(dir.y, 0.0);
    vec3 low = mix(SKY_LOW_AWAY, SKY_LOW_SUN, smoothstep(0.45, 1.0, toward));
    vec3 middle = mix(SKY_MID_AWAY, SKY_MID_SUN, smoothstep(0.4, 1.0, toward));
    vec3 top = mix(SKY_TOP_AWAY, SKY_TOP_SUN, toward);
    vec3 color = mix(hazeColor(dir) * 1.02, low, smoothstep(0.0, 0.11, lift));
    color = mix(color, middle, smoothstep(0.08, 0.32, lift));

    return mix(color, top, smoothstep(0.27, 0.8, lift));
  }

  vec3 addStreaks(vec3 color, vec3 dir) {
    vec2 plane = dir.xz / (dir.y + 0.16);
    vec2 turned = vec2(plane.x * 0.83 + plane.y * 0.55, plane.y * 0.83 - plane.x * 0.55);
    float wisps = texture(uGrain, turned * vec2(0.07, 0.66) + vec2(uTime * 0.0004, 0.0)).r;
    float gaps = texture(uGrain, turned * vec2(0.06, 0.05) + 0.37).b;
    float streak = smoothstep(0.625, 0.70, wisps * 0.62 + gaps * 0.46);
    vec3 lit = mix(STREAK_AWAY, STREAK_SUN, smoothstep(0.35, 0.95, sunward(dir)));

    return mix(color, lit, streak * smoothstep(0.05, 0.16, dir.y) * STREAKS);
  }

  vec3 addAurora(vec3 color, vec3 dir) {
    if (AURORA <= 0.0 || dir.y < 0.02) {
      return color;
    }

    float glow = 0.0;
    float height = 0.0;
    for (int i = 0; i < 2; i++) {
      float shift = float(i) * 0.41;
      float azimuth = atan(dir.x, dir.z) / 6.2831853;
      float fold = texture(uGrain, vec2(azimuth * 2.0 + uTime * 0.0012 + shift, shift + 0.13)).b;
      float hem = 0.10 + shift * 0.24 + (fold - 0.5) * 0.46;
      float above = dir.y - hem;
      float rays = texture(uGrain, vec2(azimuth * 14.0 + fold * 2.0, uTime * 0.003 + shift)).g;
      float reach = 0.10 + rays * 0.24;
      float curtain = smoothstep(-0.012, 0.012, above) * (1.0 - smoothstep(0.0, reach, above));
      float strength = curtain * (0.35 + rays * 0.9);
      height = strength > glow ? above / reach : height;
      glow = max(glow, strength);
    }

    vec3 light = mix(AURORA_LOW, AURORA_HIGH, smoothstep(0.1, 0.8, height));

    float awayFromSun = 1.0 - smoothstep(0.5, 0.95, sunward(dir));

    return mix(color, light, clamp(glow * AURORA, 0.0, 0.92) * awayFromSun);
  }

  vec3 addBanks(vec3 color, vec3 dir) {
    float azimuth = atan(dir.x, dir.z) / 6.2831853;
    vec2 bank = texture(uPanorama, vec2(azimuth, (dir.y + 0.012) / 0.36)).rg;
    float inside = step(0.5, bank.r) * step(dir.y, 0.34);
    float toward = sunward(dir);
    vec3 shade = mix(BANK_SHADE_AWAY, BANK_SHADE_SUN, toward);
    vec3 lit = mix(BANK_LIT_AWAY, BANK_LIT_SUN, toward);
    float tone = floor(bank.g / max(bank.r, 0.01) * 5.0 + 0.5) / 5.0;
    vec3 puff = mix(shade, lit, smoothstep(0.25, 0.95, tone));
    puff = mix(puff, hazeColor(dir), 0.86 - smoothstep(0.0, 0.17, dir.y) * 0.56);

    return mix(color, puff, inside);
  }

  vec3 addSun(vec3 color, vec3 dir) {
    float gap = acos(clamp(dot(dir, uSun), -1.0, 1.0));
    float size = SUN_SIZE;
    color = mix(color, SUN_GLOW, (1.0 - smoothstep(size, size * 8.0, gap)) * 0.65);
    color = mix(color, SUN_RIM, 1.0 - smoothstep(size * 1.22, size * 1.58, gap));

    return mix(color, SUN_DISC, 1.0 - step(size, gap));
  }

  vec3 skyColor(vec3 dir) {
    vec3 color = addAurora(addStreaks(skyWash(dir), dir), dir);

    return addBanks(addSun(color, dir), dir);
  }
`;
