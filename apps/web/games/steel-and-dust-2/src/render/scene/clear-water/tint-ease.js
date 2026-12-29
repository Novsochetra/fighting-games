const STEP = 8;
const STEPS = 10;

const lineUp = (before, flood) =>
  !before.basin &&
  before.zone === flood.zone - 1 &&
  before.to === flood.from &&
  before.level === flood.level;

// two zones' waters on one level, each with a look of its own, would meet in an upright line of colour:
// where the second one `eases`, the first one's tint goes on over it, thinner at each step
export function tintEases(flood, floods = []) {
  const before = flood.eases && floods.find((other) => lineUp(other, flood));
  if (!before) {
    return [];
  }

  return Array.from({ length: STEPS }, (_, i) => ({
    from: flood.from + i * STEP,
    to: flood.from + (i + 1) * STEP,
    flood: before,
    alpha: 1 - (i + 1) / (STEPS + 1),
  }));
}
