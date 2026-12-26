// under a ride's open sky a layer that stands near the road (`ride: false`: water, a wall, the
// next tiers) is left out of the still sky, as the road it stands on scrolls away under the heroes;
// the zone ahead's band brings its own down with it (`riding: 'grounded'`), and only those. As the
// ride ends its near fronts come into place: the grass at its foot (`riding: 'near'`) from below, the
// leaves over it (`'overhead'`) from above. A zone left can sink away with only what stands in it
// (`'standing'`), as roots cut to hang off the screen's top would show the cut
const isNear = (layer) => (layer.parallax ?? 1) > 1;
// a ride may name more of what hangs (`hung`), laid from the top of the screen
export const isOverhead = (layer, hung = []) =>
  (layer.offsetY ?? 0) < 0 || hung.includes(layer.name);

const RIDE_SHOWS = {
  grounded: (layer) => layer.ride === false,
  near: (layer, hung) => isNear(layer) && !isOverhead(layer, hung),
  overhead: (layer, hung) => isNear(layer) && isOverhead(layer, hung),
  standing: (layer) => isNear(layer) && !layer.hang,
};

// these ask for a band's own layers, with no plate behind them
export const isBandOnly = (riding) => Boolean(RIDE_SHOWS[riding]);

export const shownOnRide = ({ layer }, { riding, hung }) =>
  RIDE_SHOWS[riding]?.(layer, hung) ?? (!riding || layer.ride !== false);
