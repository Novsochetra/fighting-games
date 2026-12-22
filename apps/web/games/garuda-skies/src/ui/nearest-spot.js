const middleOf = ({ x, y, width, height }) => ({ x: x + width / 2, y: y + height / 2 });

export function nearestSpot(spots, from, way) {
  const start = middleOf(from);
  let best = null;
  let bestScore = Infinity;

  for (const spot of spots) {
    const place = middleOf(spot);
    const gap = { x: place.x - start.x, y: place.y - start.y };
    const ahead = gap.x * way.x + gap.y * way.y;
    const aside = Math.abs(gap.x * way.y) + Math.abs(gap.y * way.x);
    const score = ahead + aside * 2.2;
    if (spot.id !== from.id && ahead > 2 && score < bestScore) {
      best = spot;
      bestScore = score;
    }
  }

  return best;
}

export const spotAt = (spots, { x, y }, slack = 0) =>
  [...spots]
    .reverse()
    .find(
      (spot) =>
        x >= spot.x - slack &&
        y >= spot.y - slack &&
        x < spot.x + spot.width + slack &&
        y < spot.y + spot.height + slack,
    ) ?? null;
