export const LAND_GLSL = `
  uniform sampler2D uPaint;
  uniform vec3 uShadowSun;
  uniform vec2 uDrift;

  float stepped(float value, float count, float dither) {
    return floor(value * count + 0.5 + (dither - 0.5) * 0.5) / count;
  }

  float cloudCover(vec2 spot, float height) {
    vec2 slant = uShadowSun.xz / uShadowSun.y * max(CLOUD_BASE - height, 0.0);

    return smoothstep(14.0, 44.0, textureLod(uPuffs, (spot + slant + uDrift) / TILE, 1.0).r);
  }

  float heightAt(vec2 spot) {
    return textureLod(uRelief, spot / TILE + TEXEL_SHIFT, 0.0).r;
  }

  // The land is painted from above, so a cliff's paint is a smear down its face. There the grit is
  // taken from the side instead: ledges that follow the rock's height, broken by cracks.
  float cliffGrit(vec2 spot, float height, vec2 slope) {
    float along = slope.x * slope.x > slope.y * slope.y ? spot.y : spot.x;
    float ledges = texture(uGrain, vec2(along * 11.0 / TILE, height * 0.0092)).b - 0.5;
    float cracks = texture(uGrain, vec2(along * 150.0 / TILE, height * 0.0061)).r - 0.5;
    float chips = texture(uGrain, vec2(along * 260.0 / TILE, height * 0.026)).g - 0.5;

    return ledges * 1.5 + cracks * 0.8 + chips * 0.7;
  }

  float flatGrit(vec2 spot, float dist) {
    float coarse = texture(uGrain, spot * 58.0 / TILE).r * 0.6;
    float speckle = coarse + texture(uGrain, spot * 201.0 / TILE).g * 0.4 - 0.5;
    float fine = 1.0 - smoothstep(120.0, 520.0, dist);

    return speckle + (texture(uGrain, spot * 534.0 / TILE).r - 0.5) * fine * 0.8;
  }

  vec3 landTexel(vec2 spot, float dist, float detail, float dither, float shadow) {
    vec4 paint = textureLod(uPaint, spot / TILE + TEXEL_SHIFT, detail);
    float near = 1.0 - smoothstep(250.0, 1500.0, dist);
    float height = heightAt(spot);
    vec2 slope = vec2(heightAt(spot + vec2(6.0, 0.0)), heightAt(spot + vec2(0.0, 6.0))) - height;
    float steep = smoothstep(4.5, 9.0, length(slope)) * (1.0 - smoothstep(900.0, 3200.0, dist));
    float speckle = flatGrit(spot, dist);
    if (steep > 0.0) {
      speckle = mix(speckle, cliffGrit(spot, height, slope), steep);
      near = max(near, steep);
    }

    float glow = paint.a * (1.0 - shadow);
    glow = clamp(glow + speckle * near * 0.42 * (0.35 + glow), 0.0, 1.0);
    glow = stepped(glow, 5.0, dither);
    vec3 albedo = paint.rgb * (1.0 + speckle * near * 0.34);

    return albedo * mix(SHADED, SUNLIT, glow) + SHADE_GLOW * (1.0 - glow);
  }

  vec3 shadeLand(vec3 offset, vec2 spot, float height, float dist, float dither) {
    float detail = max(0.0, log2(dist * uPixelAngle / 6.0) + 0.1);
    float shadow = max(cloudCover(spot, height) * 0.86, jetShadow(offset) * 0.9);
    vec3 color = landTexel(spot, dist, detail, dither, shadow);
    color *= 1.0 + flashLight(offset) * vec3(1.6, 1.0, 0.45);

    return scorch(color, offset.xz, spot, dither);
  }
`;
