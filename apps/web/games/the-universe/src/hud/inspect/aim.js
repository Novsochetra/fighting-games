const GRIP = 26;
const FAVOUR_THE_NEAR_CENTRE = 10;

// A moon in front of its planet lies inside both circles, so the one whose centre is nearer wins.
function distanceTo(point, { x, y, radius, haze = 0 }) {
  const away = Math.hypot(point.x - x, point.y - y);
  const gap = Math.max(0, away - radius);

  return {
    gap: gap + haze,
    score: gap + haze + FAVOUR_THE_NEAR_CENTRE * Math.min(1, away / radius),
  };
}

export function nearestTo(point, candidates) {
  const inReach = candidates
    .filter(({ place }) => place)
    .map(({ target, place }) => ({ target, ...distanceTo(point, place) }))
    .filter(({ gap }) => gap < GRIP)
    .sort((one, other) => one.score - other.score);

  return inReach[0]?.target ?? null;
}
