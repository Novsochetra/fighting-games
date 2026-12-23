// one spot of the curve that runs through the two middle ones of four spots (Catmull and Rom's)
function between([before, from, to, after], share, side) {
  const [one, two, three, four] = [before[side], from[side], to[side], after[side]];
  const slow = three - one;
  const quick = 2 * one - 5 * two + 4 * three - four;
  const last = 3 * (two - three) + four - one;

  return two + (share * (slow + share * (quick + share * last))) / 2;
}

const easedOnce = (points) =>
  points.map((point, i) => {
    const [before, after] = [points[i - 1], points[i + 1]];
    const middle = (side) => (before[side] + 2 * point[side] + after[side]) / 4;

    return before && after ? { x: middle('x'), y: middle('y') } : point;
  });

export function eased(points, times) {
  let spots = points;
  for (let i = 0; i < times; i++) {
    spots = easedOnce(spots);
  }

  return spots;
}

export function curveThrough(points, steps) {
  const spots = [];
  for (let i = 0; i < points.length - 1; i++) {
    const four = [points[i - 1] ?? points[i], points[i], points[i + 1]];
    four.push(points[i + 2] ?? points[i + 1]);
    for (let step = 0; step < steps; step++) {
      const share = step / steps;
      spots.push({ x: between(four, share, 'x'), y: between(four, share, 'y') });
    }
  }

  return [...spots, ...points.slice(-1)];
}

// spots `gap` apart along a line of points, the first of them `from` down it, each with its `share` of
// the way
export function spotsAlong(points, { gap, from = 0 }) {
  const lengths = points
    .slice(1)
    .map((point, i) => Math.hypot(point.x - points[i].x, point.y - points[i].y));
  const whole = lengths.reduce((sum, length) => sum + length, 0);
  const spots = [];
  let passed = 0;
  lengths.forEach((length, i) => {
    for (let at = from + spots.length * gap; at < passed + length; at = from + spots.length * gap) {
      const share = (at - passed) / length;
      const [start, end] = [points[i], points[i + 1]];
      spots.push({
        x: start.x + (end.x - start.x) * share,
        y: start.y + (end.y - start.y) * share,
        share: at / whole,
      });
    }

    passed += length;
  });

  return spots;
}
