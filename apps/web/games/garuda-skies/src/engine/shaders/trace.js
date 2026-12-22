export const TRACE_GLSL = `
  uniform sampler2D uPeaks;
  uniform sampler2D uRelief;
  uniform sampler2D uPuffPeaks;
  uniform sampler2D uPuffs;
  uniform float uPixelAngle;

  // Land is never lower than the water; a cloud layer has nothing at all between its puffs.
  float solidTop(float height, int gappy) {
    return gappy == 0 ? max(height, 0.0) : height < 13.0 ? -1000.0 : height;
  }

  float topAt(sampler2D surface, vec2 cell, vec3 setup) {
    return solidTop(textureLod(surface, (cell + 0.5) * setup.x, setup.y).r, int(setup.z));
  }

  float pierce(sampler2D surface, vec4 path, vec2 rise, vec2 span, vec3 setup) {
    float above = span.x;

    for (int i = 0; i <= 3; i++) {
      float dist = mix(span.x, span.y, float(i) / 3.0);
      if (rise.x + rise.y * dist > topAt(surface, path.xy + path.zw * dist, setup)) {
        above = dist;
        continue;
      }

      for (int j = 0; j < 5 && i > 0; j++) {
        float middle = (above + dist) * 0.5;
        bool clear = rise.x + rise.y * middle > topAt(surface, path.xy + path.zw * middle, setup);
        above = clear ? middle : above;
        dist = clear ? dist : middle;
      }

      return dist;
    }

    return -1.0;
  }

  // span: where to start, where to stop, a cell's size and the highest top anywhere.
  // setup: the map's width, the most steps, the finest level and whether the layer has gaps.
  float march(sampler2D peaks, sampler2D surface, vec3 origin, vec3 dir, vec4 span, ivec4 setup) {
    float cellSize = span.z;
    float dist = span.x;
    vec2 slope = dir.xz / cellSize;
    slope = mix(slope, vec2(1e-7), lessThan(abs(slope), vec2(1e-7)));
    vec2 start = origin.xz / cellSize;
    vec2 inverse = 1.0 / slope;
    vec2 ahead = step(vec2(0.0), slope);
    vec2 lean = sign(slope) * 0.002;
    int level = 4;

    for (int i = 0; i < setup.y; i++) {
      float height = origin.y + dir.y * dist;
      if (dist > span.y || height < 0.0 || (height > span.w && dir.y >= 0.0)) {
        return -1.0;
      }

      float size = exp2(float(level));
      vec2 cell = floor((start + slope * dist + lean) / size);
      vec2 exits = ((cell + ahead) * size - start) * inverse;
      float leave = max(min(exits.x, exits.y), dist);
      float peak = texelFetch(peaks, ivec2(cell) & ((setup.x >> level) - 1), level).r;

      if (min(height, origin.y + dir.y * leave) > peak) {
        dist = leave;
        level = min(level + 1, 8);
        continue;
      }

      int finest = max(setup.z, int(log2(max(dist * uPixelAngle / cellSize, 1.0))));
      if (level > finest) {
        level--;
        continue;
      }

      if (dir.y < 0.0) {
        dist = max(dist, min(leave, (peak + 0.5 - origin.y) / dir.y));
        leave = min(leave, (-0.05 - origin.y) / dir.y);
      }

      vec3 reading = vec3(1.0 / float(setup.x), float(level), float(setup.w));
      float hit = pierce(surface, vec4(start, slope), vec2(origin.y, dir.y), vec2(dist, leave), reading);
      if (hit >= 0.0) {
        return hit;
      }

      dist = leave;
    }

    return dist;
  }
`;
