// the daylight and the candles' pools are painted in the scene's air instead
// (src/data/backdrops/bokor-lights.js)
export const CELLAR_LIGHTS = [
  { kind: 'wash', color: 'dark', from: -300, to: 1152, alpha: 0.26 },
  {
    kind: 'wash',
    color: 'amber',
    from: 960,
    to: 1152,
    topRise: 216,
    bottomRise: -32,
    alpha: 0,
    alphaTo: 0.12,
    litAlpha: 0.04,
    litAlphaTo: 0.2,
  },
];
