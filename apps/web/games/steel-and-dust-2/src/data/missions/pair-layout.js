// where the two lions of a pair sit and leap, from the zone's left wall: `plinths` the leader's and
// its twin's, `rise` how far a plinth that is only a picture stands over the floor, `faces` the way
// each looks as it sits, and `perch` the ledge the twin drops from, `up` over the floor
export function layoutPair({ plinths, rise = 0, faces = [1, -1], perch }, left) {
  return {
    plinths: plinths.map((at) => left + at),
    rise,
    faces,
    perch: { x: left + perch.at, up: perch.up },
  };
}
