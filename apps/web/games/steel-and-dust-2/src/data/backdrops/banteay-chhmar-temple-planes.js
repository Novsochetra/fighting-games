// The planes of the four scenes inside the temple are one long picture each. `shiftX` is how far before
// the zone's left wall a picture starts, in its own plane; each shows as its zone's sky does.
export const plane = (name, parallax, shiftX = 0, extra = {}) => ({
  name,
  parallax,
  anchor: 'zone',
  shiftX,
  once: true,
  fade: true,
  ...extra,
});

// what is close to the road stays with it when a ride leaves
export const beside = (name, parallax, shiftX = 0, extra = {}) =>
  plane(name, parallax, shiftX, { ride: false, ...extra });

// on the road's own plane: a column of the picture is the zone's offset less `shiftX`
export const standing = (name, shiftX, extra = {}) => ({
  name,
  parallax: 1,
  anchor: 'zone',
  shiftX,
  once: true,
  ride: false,
  ...extra,
});

export const clouds = (name, drift) => ({
  name,
  parallax: 0.05,
  anchor: 'zone',
  fade: true,
  drift,
});
