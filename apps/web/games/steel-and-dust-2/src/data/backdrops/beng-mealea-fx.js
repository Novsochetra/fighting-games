import { numbered } from './beng-mealea-frames.js';

// light on black and what thins into the air (assets/backdrops/beng-mealea/fx/), in the sets more than one
// zone plays, or the Ap does; a zone names only what it plays in its pieces (`fx`)
export const FX = {
  flameLamp: numbered('flame-lamp', 8),
  flameCandle: numbered('flame-candle', 6),
  smokeOut: numbered('smoke-out', 7),
  dripShort: numbered('drip-short', 9),
  her: [
    ...['her-light', 'her-wait', 'moth'].flatMap((name) => numbered(name, 4)),
    'her-halo',
    'her-halo-small',
    'her-pool',
  ],
  // the light, the marks and the bursts of the one who waits in the court (render/fighters/ap-light.js)
  ap: [
    ...['ap-streak', 'ap-streak-25', 'ap-streak-45', 'ap-lash'].flatMap((name) => [
      name,
      `${name}-turned`,
    ]),
    ...['ap-mist-far', 'ap-mist-near'],
    ...numbered('ap-burst', 4),
    ...numbered('ap-column', 4),
    ...numbered('ap-ring', 3),
    ...['loose', 'corbel', 'lotus'].flatMap((stone) => [
      `dress/heap-stone-${stone}`,
      `dress/heap-stone-${stone}-broken`,
    ]),
  ],
  flood: [
    ...numbered('ring-flood', 6),
    ...numbered('splash-large-flood', 9),
    ...numbered('trickle-cool', 4),
  ],
};
