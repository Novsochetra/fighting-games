// where a boss who is only a head and two claws belongs in his zone, from its left wall: the place he
// fights at and the gongs on each side
export function layoutFaceHome({ faceHome }, left) {
  if (!faceHome) {
    return {};
  }

  const { at, gongs } = faceHome;

  return {
    faceHome: {
      x: left + at,
      gongs: gongs.map((gong) => left + gong),
    },
  };
}
