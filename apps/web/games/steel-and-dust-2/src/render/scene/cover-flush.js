// where what leaves a cover is, `age` ticks after it left: it climbs `flushRise` and goes
// `flushAway` a tick, levels off where its top reaches row `flushCeiling`, and one that jumps goes
// up and down again by `flushHop` over the whole of its pictures
export function flushPlace(tell, { age, spot, height, share }) {
  const level = Math.min(spot.top, (tell.flushCeiling ?? -Infinity) + height);
  const climbed = spot.top - age * (tell.flushRise ?? 0);
  const hop = (tell.flushHop ?? 0) * 4 * share * (1 - share);

  return {
    x: spot.x + Math.round(age * (tell.flushAway ?? 0)),
    bottom: Math.round(Math.max(level, climbed) - hop),
  };
}

// a tell may show something else under a roof (`roofed`), where a bird has no sky to leave into
export function tellUnder(tell, cover, terrain) {
  const isRoofed = terrain?.ceilings?.some(({ from, to }) => cover.x >= from && cover.x < to);

  return (isRoofed && tell?.roofed) || tell;
}
