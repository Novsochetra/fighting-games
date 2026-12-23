// the waded water (`shallows` with `wade`) round a spot under its line, or null: a deck over it is
// dry, and so is whoever is in the air
export const waterRound = (spans, { x, y, airborne = false }) =>
  airborne ? null : (spans.find(({ from, to, level }) => x >= from && x < to && y > level) ?? null);
