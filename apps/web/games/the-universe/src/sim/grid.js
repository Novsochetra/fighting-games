function build(level) {
  const p = (1 + Math.sqrt(5)) / 2;
  const verts = [
    [-1, p, 0],
    [1, p, 0],
    [-1, -p, 0],
    [1, -p, 0],
    [0, -1, p],
    [0, 1, p],
    [0, -1, -p],
    [0, 1, -p],
    [p, 0, -1],
    [p, 0, 1],
    [-p, 0, -1],
    [-p, 0, 1],
  ].map(unit);
  let faces = [
    [0, 11, 5],
    [0, 5, 1],
    [0, 1, 7],
    [0, 7, 10],
    [0, 10, 11],
    [1, 5, 9],
    [5, 11, 4],
    [11, 10, 2],
    [10, 7, 6],
    [7, 1, 8],
    [3, 9, 4],
    [3, 4, 2],
    [3, 2, 6],
    [3, 6, 8],
    [3, 8, 9],
    [4, 9, 5],
    [2, 4, 11],
    [6, 2, 10],
    [8, 6, 7],
    [9, 8, 1],
  ];
  for (let l = 0; l < level; l++) {
    const cache = new Map(),
      next = [];
    const mid = (a, b) => {
      const key = a < b ? a * 100000 + b : b * 100000 + a;
      if (!cache.has(key)) {
        verts.push(
          unit([verts[a][0] + verts[b][0], verts[a][1] + verts[b][1], verts[a][2] + verts[b][2]]),
        );
        cache.set(key, verts.length - 1);
      }

      return cache.get(key);
    };
    for (const [a, b, c] of faces) {
      const x = mid(a, b),
        y = mid(b, c),
        z = mid(c, a);
      next.push([a, x, z], [b, y, x], [c, z, y], [x, y, z]);
    }

    faces = next;
  }

  const near = verts.map(() => new Set());
  for (const [a, b, c] of faces) {
    near[a].add(b).add(c);
    near[b].add(a).add(c);
    near[c].add(a).add(b);
  }

  return { n: verts.length, dirs: verts, near: near.map((s) => [...s].sort((a, b) => a - b)) };
}

function unit(v) {
  const l = Math.hypot(v[0], v[1], v[2]);

  return [v[0] / l, v[1] / l, v[2] / l];
}

export const cells = build(3);
export const regions = build(2);

export function nearest(grid, d, k = 1, start = 0) {
  if (k === 1) {
    let best = start;
    const dot = (i) => grid.dirs[i][0] * d[0] + grid.dirs[i][1] * d[1] + grid.dirs[i][2] * d[2];
    let bd = dot(best);
    for (;;) {
      let moved = false;
      for (const j of grid.near[best]) {
        const v = dot(j);
        if (v > bd) {
          bd = v;
          best = j;
          moved = true;
        }
      }

      if (!moved) {
        return best;
      }
    }
  }

  const c = nearest(grid, d);

  return [c, ...grid.near[c]];
}

export function sampler(grid, d, start = 0) {
  const c = nearest(grid, d, 1, start);
  const ids = [c, ...grid.near[c]],
    w = [];
  const reach = grid.n > 200 ? 0.0135 : 0.05;
  let sum = 0;
  for (const i of ids) {
    const g = grid.dirs[i],
      q = 2 * (1 - (g[0] * d[0] + g[1] * d[1] + g[2] * d[2]));
    const k = Math.exp((-q / reach) * 1.6);
    w.push(k);
    sum += k;
  }

  return { ids, w: w.map((x) => x / sum) };
}

export const mix = (s, field) => {
  let v = 0;
  for (let i = 0; i < s.ids.length; i++) {
    v += s.w[i] * field[s.ids[i]];
  }

  return v;
};
