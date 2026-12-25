export function stepByWalls(space, { from, to }) {
  if (!space.isInside(to) && !space.isInside(from)) {
    return to;
  }

  const beside = space.besideWalls(to);

  return space.openness(beside) > 0 ? from : beside;
}

export function underRoof({ radius, rise }, { roof, ground }) {
  if (radius <= roof) {
    return { radius, rise };
  }

  return { radius: Math.max(roof, ground), rise: Math.min(0, rise) };
}
