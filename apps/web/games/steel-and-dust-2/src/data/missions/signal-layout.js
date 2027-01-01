// the places of the Signal Tyrant in his zone, from its left wall: the slab that tips under him, the dig, the
// crown and the masts of his ship, and the keeper his threads wake. Rows are the picture's own
export function layoutSignal({ signal }, left) {
  if (!signal) {
    return {};
  }

  const { slab, dig, crown, masts, keeper } = signal;
  const there = (place) => ({ ...place, x: left + place.x });

  return {
    signal: {
      slab: { ...slab, from: left + slab.from, to: left + slab.to },
      dig: { ...dig, from: left + dig.from, to: left + dig.to },
      crown: there(crown),
      masts: masts.map(there),
      keeper: { ...there(keeper), eyes: keeper.eyes.map(there), foot: left + keeper.foot },
    },
  };
}
