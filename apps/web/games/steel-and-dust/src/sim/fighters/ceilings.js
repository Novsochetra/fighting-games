// a fighter's head stands this far over its feet, grown with its scale
const HEAD = 30;

function overhead(ceiling, x) {
  return x >= ceiling.from && x <= ceiling.to;
}

// a body rising into a solid block overhead stops under it and falls back; only its rise is
// stopped, so it never sticks to the block or slides along it
export function bumpCeiling(terrain, fighter, from) {
  if (!terrain.ceilings || fighter.vy >= 0) {
    return;
  }

  const head = HEAD * (fighter.scale ?? 1);
  for (const ceiling of terrain.ceilings) {
    const crossed = from.y - head >= ceiling.bottom && fighter.y - head < ceiling.bottom;
    if (crossed && overhead(ceiling, fighter.x)) {
      fighter.y = ceiling.bottom + head;
      fighter.vy = 0;
    }
  }
}
