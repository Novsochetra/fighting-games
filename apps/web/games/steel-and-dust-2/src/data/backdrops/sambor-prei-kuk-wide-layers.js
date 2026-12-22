import { far, mid, near, water } from './sambor-prei-kuk-layers.js';

// a layer whose left edge stands on the screen's left as its zone starts already shows while the
// zone before it fades, so the western zones' are painted on past that edge: 534 px of walking's worth
const led = (layer, start) => (name, extra) => layer(name, { shiftX: -start, ...extra });

export const wideFar = led(far, 64);
export const wideMid = led(mid, 134);
export const wideNear = led(near, 240);
export const wideWater = led(water, 320);

// the ravine's far rim, a little nearer than any other zone's
export const wideRim = (name, extra) => wideNear(name, { parallax: 0.5, shiftX: -267, ...extra });
