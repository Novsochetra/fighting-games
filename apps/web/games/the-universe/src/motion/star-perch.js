const LEAST_ROOM = 18000;
const ROOM_IN_REACHES = 2.4;
// small dead stars show off far outside their own ball: a black hole's disk, a pulsar's beams
const REACH_IN_SIZES = { hole: 6, pulsar: 8, whitedwarf: 6, ember: 3 };

const reachOf = ({ size, phase }) => size * (REACH_IN_SIZES[phase] ?? 1);

// a ship flies in the frame of the nearest world; with no worlds, the star takes that part
export const starPerch = (star) => ({
  world: { kind: 'star', isStar: true, i: -1, host: -1, radius: reachOf(star) },
  ground: { height: () => star.size, seaR: 0 },
});

export function roomAround(planets, unit, star) {
  return planets.length
    ? Math.max(...planets.map(({ dist }) => dist)) * unit
    : Math.max(LEAST_ROOM, reachOf(star) * ROOM_IN_REACHES);
}
