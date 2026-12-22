// each picture's left edge stands on the screen's left as its zone starts, and gives way with it
const layer =
  (parallax) =>
  (name, extra = {}) => ({
    name,
    parallax,
    anchor: 'zone',
    fade: true,
    ...extra,
  });

// a sky already shows, faint, up to 200 px before its own stretch starts
export const plate = (name) => ({ name, parallax: 0.03, shiftX: -8 });
export const far = layer(0.12);
export const mid = layer(0.25);
export const near = layer(0.45);
export const water = layer(0.6);
export const front = (name, extra = {}) => ({ name, parallax: 1.3, anchor: 'zone', ...extra });
export const overhead = (name, extra = {}) => ({
  name,
  parallax: 1.2,
  anchor: 'zone',
  bob: 1,
  ...extra,
});

// a strip painted on past its zone's left edge, by as much as is seen of it while the zone comes in
export const strip = (name, parallax, extra = {}) =>
  layer(parallax)(name, { shiftX: -Math.round(parallax * 342), ...extra });

// a strip that starts with its zone and stays behind when a ride leaves it
export const still = (name, parallax, extra = {}) =>
  layer(parallax)(name, { ride: false, ...extra });

// one thing standing at its own depth, its picture's left edge `at` that far into the zone's first
// screen
export const landmark = (name, parallax, at, extra = {}) =>
  layer(parallax)(name, { shiftX: at, once: true, ride: false, ...extra });
