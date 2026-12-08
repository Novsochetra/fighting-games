// the masonry laid on Koh Ker's tall walls under their walk lines (a negative raise is how far a
// piece's foot is below the walk line): kerb bands along a run, piers standing out of a wall with
// their tops `top` under the walk line, and what sits in a wall (niches, drains, moss, cracks)
const BAND = 32;

// a back wall's ends broken off course by course (`broken`), not cut straight
export const BROKEN = { broken: true };

export const band = (name, [from, to], below) =>
  Array.from({ length: Math.ceil((to - from) / BAND) }, (_, i) => [
    from + BAND / 2 + i * BAND,
    name,
    -below,
  ]);

export const piers = (name, tall, offsets, top = 6) =>
  offsets.map((offset) => [offset, `${name}-${tall}`, -(tall + top)]);

export const inWall = (name, places) => places.map(([offset, below]) => [offset, name, -below]);
