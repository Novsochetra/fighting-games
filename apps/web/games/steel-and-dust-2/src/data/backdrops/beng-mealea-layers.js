// what the zones' scenes are written with. A layer keeps to its own zone (`anchor`): its left edge
// lies `shiftX` along from the screen's left as the zone starts
const FAR = 0.12;

export const laid = (name, parallax, shiftX, extra = {}) => ({
  name,
  parallax,
  anchor: 'zone',
  shiftX,
  once: true,
  fade: true,
  ...extra,
});

// a far strip is as wide as its zone and the road on both its sides need at that drift
export const far = (name, extra) => laid(name, FAR, -70, extra);

// what stands near the road goes with it on a ride
export const standing = (name, parallax, shiftX, extra = {}) =>
  laid(name, parallax, shiftX, { ride: false, ...extra });

export const plate = (name, extra = {}) => ({ name, parallax: 0.03, shiftX: -12, ...extra });
