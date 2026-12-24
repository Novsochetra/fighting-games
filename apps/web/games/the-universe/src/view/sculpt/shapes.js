import { add, between, cross, dot, flipped, minus, mix, unit } from './vectors.js';
import { raised, spotOn } from './skins.js';

function joinRows(clay, rows, isClosed) {
  rows.slice(1).forEach((row, i) => {
    const before = rows[i];
    const links = isClosed ? row.length : row.length - 1;

    for (let j = 0; j < links; j++) {
      const next = (j + 1) % row.length;
      clay.quad(before[j], before[next], row[next], row[j]);
    }
  });
}

export function wrap(clay, skin, { from, to, steps = 8, sides = 16 }) {
  const rows = between(from, to, steps).map((height) =>
    Array.from({ length: sides }, (_, i) => clay.point(spotOn(skin, i / sides, height))),
  );

  joinRows(clay, rows, true);
}

function flatFace(clay, corners, inside) {
  const [one, two, three] = corners;
  const facing = unit(cross(minus(two, one), minus(three, one)));
  const out = dot(facing, minus(one, inside)) < 0 ? flipped(facing) : facing;

  return corners.map((at) => clay.point({ at, out }));
}

function ends(clay, spots, edge) {
  for (const [spot, near] of [
    [spots[0], spots[1]],
    [spots.at(-1), spots.at(-2)],
  ]) {
    const corners = flatFace(clay, edge(spot), near.at);
    corners.slice(2).forEach((corner, i) => clay.face(corners[0], corners[i + 1], corner));
  }
}

function sidesAlong(spots, isClosed) {
  const count = spots.length;

  return spots.map(({ out }, i) => {
    const before = isClosed ? spots[(i - 1 + count) % count] : spots[Math.max(0, i - 1)];
    const after = isClosed ? spots[(i + 1) % count] : spots[Math.min(count - 1, i + 1)];

    return unit(cross(out, minus(after.at, before.at)));
  });
}

export function band(clay, spots, profile, { isClosed = false } = {}) {
  const sides = sidesAlong(spots, isClosed);
  const laid = spots.map(({ at, out }, i) => ({ at, out, side: sides[i] }));
  const place = ({ at, out, side }, [across, up]) => add(add(at, side, across), out, up);

  profile.slice(1).forEach((to, i) => {
    const from = profile[i];
    const [run, rise] = [to[0] - from[0], to[1] - from[1]];
    const rows = laid.map((spot) => {
      const out = unit(add(add([0, 0, 0], spot.out, run), spot.side, -rise));

      return [from, to].map((corner) => clay.point({ at: place(spot, corner), out }));
    });
    joinRows(clay, isClosed ? [...rows, rows[0]] : rows, false);
  });

  if (!isClosed && profile.length > 2) {
    ends(clay, laid, (spot) => profile.map((corner) => place(spot, corner)));
  }
}

export const strapProfile = (width, height, bevel = height * 0.45) => [
  [-width / 2, -height * 0.3],
  [-width / 2, height - bevel],
  [-width / 2 + bevel, height],
  [width / 2 - bevel, height],
  [width / 2, height - bevel],
  [width / 2, -height * 0.3],
];

// between far corners a plate would cut through a round skin
const subdivided = (outline, pieces) =>
  outline.flatMap((corner, i) => {
    const next = outline[(i + 1) % outline.length];

    return between(0, 1, pieces)
      .slice(0, -1)
      .map((share) => mix(corner, next, share));
  });

const middleOf = (points) =>
  points[0].map((_, i) => points.reduce((sum, point) => sum + point[i], 0) / points.length);

export function patch(clay, skin, corners, look) {
  const { rise = 0.01, bevel = 0.006, rings = 2, dome = 0, pieces = 4 } = look;
  const outline = subdivided(corners, pieces);
  const middle = middleOf(outline);
  const lift = (inward) => rise + dome * (1 - (1 - inward) ** 2);
  const spotAt = (corner, inward) => {
    const [across, along] = mix(corner, middle, inward);

    return raised(spotOn(skin, across, along), lift(inward));
  };
  const top = between(0, 1, rings)
    .slice(0, -1)
    .map((inward) => outline.map((corner) => spotAt(corner, inward)));

  const rows = top.map((ring) => ring.map((spot) => clay.point(spot)));
  joinRows(clay, rows, true);
  const peak = clay.point(spotAt(middle, 1));
  rows.at(-1).forEach((spot, i, row) => clay.face(peak, spot, row[(i + 1) % row.length]));

  skirt(clay, top[0], { rise, bevel });
}

function skirt(clay, edge, { rise, bevel }) {
  const sides = sidesAlong(edge, true);
  const middle = middleOf(edge.map(({ at }) => at));
  const outward = edge.map(({ at }, i) => {
    const isInward = dot(sides[i], minus(at, middle)) < 0;

    return isInward ? flipped(sides[i]) : sides[i];
  });
  const row = (spread, drop, tilt) =>
    edge.map(({ at, out }, i) =>
      clay.point({
        at: add(add(at, outward[i], spread), out, -drop),
        out: unit(add(outward[i], out, tilt)),
      }),
    );

  joinRows(clay, [row(0, 0, 1), row(bevel, bevel, 1)], true);
  joinRows(clay, [row(bevel, bevel, 0), row(bevel, rise * 1.4 + 0.004, 0)], true);
}
