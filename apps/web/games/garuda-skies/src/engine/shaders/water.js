export const WATER_GLSL = `
  uniform float uReflect;

  vec3 depthTone(float depth) {
    vec3 color = WATER_0;
    color = mix(color, WATER_1, step(9.0, depth));
    color = mix(color, WATER_2, step(24.0, depth));
    color = mix(color, WATER_3, step(48.0, depth));
    color = mix(color, WATER_4, step(88.0, depth));
    color = mix(color, WATER_5, step(150.0, depth));

    return mix(color, WATER_6, step(235.0, depth));
  }

  vec3 reflection(vec3 dir, vec2 spot, float dither) {
    vec3 color = skyColor(dir);
    if (uReflect < 0.5) {
      return color;
    }

    vec4 span = vec4(14.0, 7000.0, 6.0, 1250.0);
    float dist = march(uPeaks, uRelief, vec3(spot.x, 0.6, spot.y), dir, span, ivec4(2048, 44, 1, 0));
    if (dist < 0.0) {
      return color;
    }

    vec3 land = landTexel(spot + dir.xz * dist, 4000.0, 1.5, dither, 0.0);

    return mix(land * 0.86, hazeColor(dir), hazeAmount(dist));
  }

  // Every pattern on the ground repeats a whole number of times per tile, or the tile's edge shows
  // as a line.
  float glitter(vec3 dir, vec2 spot, float dist) {
    vec3 needed = normalize(uSun - dir);
    float slope = length(needed.xz) / max(needed.y, 0.02);
    float chance = exp(-slope * slope / GLITTER_WIDTH);
    float scale = exp2(floor(log2(max(dist * uPixelAngle, 0.5)))) * 256.0;
    float first = texture(uGrain, spot / scale + uTime * vec2(0.021, 0.013)).a;
    float second = texture(uGrain, spot.yx / scale - uTime * vec2(0.017, 0.023) + 0.5).a;

    float overhead = 1.0 - smoothstep(0.75, 1.0, -dir.y) * 0.45;

    return step(1.0 - chance * 0.72 * overhead, first * 0.5 + second * 0.5);
  }

  float shoreFoam(float shore, vec2 spot, float dist) {
    float wobble = texture(uGrain, spot * 37.0 / TILE).r - 0.5;
    float lace = texture(uGrain, spot * 136.0 / TILE + uTime * 0.008).g;
    float footprint = dist * uPixelAngle * 0.7;
    float swash = (3.6 + 2.6 * sin(uTime * 0.9 + wobble * 22.0)) * FOAM_WIDTH + footprint;
    float foam = step(shore, swash);
    float roll = fract(uTime * 0.07 + wobble * 1.7);
    float crest = abs(shore - mix(34.0, 5.0, roll) * FOAM_WIDTH);
    float broken = step(crest, 1.3 + footprint) * step(0.52 - roll * 0.2, lace);

    return max(foam, broken * step(footprint, 9.0) * step(0.5, FOAM_WIDTH));
  }

  vec3 openWater(vec3 dir, vec2 spot, vec2 reach, float dither) {
    float shore = reach.x;
    float dist = reach.y;
    float slow = texture(uGrain, spot * 5.0 / TILE + uTime * 0.0006).b - 0.5;
    vec2 drift = uTime * vec2(0.004, 0.007);
    float ripple = texture(uGrain, spot * vec2(47.0, 29.0) / TILE + drift).g - 0.5;
    float stroke = texture(uGrain, spot * vec2(20.0, 14.0) / TILE - drift * 0.4).r - 0.5;
    float open = smoothstep(30.0, 160.0, shore);
    float depth = min(shore / CLEARNESS, 262.0) + ripple * (12.0 + open * 60.0);
    depth += stroke * open * 150.0 + slow * open * 330.0;
    vec3 color = depthTone(depth + (dither - 0.5) * (4.0 + open * 26.0));
    // Under thin haze flat navy turns to its next dither in a ruler-straight line, unless its tone
    // wavers.
    color *= 1.0 + (ripple * 0.36 + stroke * 0.3) * open;

    float calm = 1.0 / (1.0 + dist * 0.0012);
    vec3 mirrored = reflect(dir, normalize(vec3(ripple * 0.34 * calm, 1.0, stroke * 0.34 * calm)));
    mirrored.y = max(abs(mirrored.y), 0.015);
    float grazing = max(pow(1.0 - clamp(-dir.y, 0.0, 1.0), 4.0) * 0.9 - 0.04, 0.0);

    return grazing > 0.0 ? mix(color, reflection(normalize(mirrored), spot, dither), grazing) : color;
  }

  vec3 shadeWater(vec3 offset, vec3 dir, vec2 spot, float dist, float dither) {
    float detail = max(0.0, log2(dist * uPixelAngle / 6.0));
    vec4 paint = textureLod(uPaint, spot / TILE + TEXEL_SHIFT, detail);
    float shore = -textureLod(uRelief, spot / TILE + TEXEL_SHIFT, min(detail, 3.0)).g;
    float shade = smoothstep(0.1, 0.9, max(cloudCover(spot, 0.0), 1.0 - paint.a)) * 0.8;
    float shadow = max(shade, jetShadow(offset));
    // What floats (a reef, an ice sheet) is painted on the water's own texels; open water is black.
    float bright = max(paint.r, max(paint.g, paint.b));
    float floating = step(0.34 + (dither - 0.5) * 0.12, bright) * step(3.0, shore);
    // Texels at the edge are half black: their colour is brought back to full strength.
    vec3 drifting = paint.rgb * clamp(0.6 / max(bright, 0.1), 1.0, 2.2);

    float solid = floating * FLOAT_SOLID;
    vec3 color = solid > 0.99 ? drifting
      : mix(openWater(dir, spot, vec2(shore, dist), dither), drifting, solid);
    // On white ice a dotted shadow reads as holes, so there it is one flat tone.
    color *= mix(vec3(1.0), WATER_SHADOW, mix(step(dither, shadow), shadow, solid));
    float glints = glitter(dir, spot, dist) * (1.0 - shadow) * (1.0 - floating * 0.7);
    color = mix(color, GLITTER, glints);
    color *= 1.0 + flashLight(offset) * vec3(1.2, 0.8, 0.4);
    color = scorch(color, offset.xz, spot, dither);

    float broken = step(dither * 0.6 + 0.2, brokenFoam(offset.xz, spot));
    float foam = max(shoreFoam(shore, spot, dist) * step(0.02, FOAM_WIDTH), broken);

    return mix(color, mix(FOAM, FOAM_SHADE, shadow), foam);
  }
`;
