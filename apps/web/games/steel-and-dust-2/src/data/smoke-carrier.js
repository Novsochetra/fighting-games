// how the Smoke Carrier fights, in ticks and world pixels (brains/enemy/smoke-carrier.js,
// hazards/smoke-pots.js)
export const SMOKE_CARRIER_TUNING = {
  // where he works from, behind the raiders who close in
  keepAway: [90, 150],
  throwFrom: 56,
  throwTo: 190,
  // his pots break this far short of the hero, so a cloud lies where the others come at him
  short: 36,
  // clouds of his and pots still in the air, together
  mostClouds: 2,
  potWait: [150, 230],
  // the hand that lets go, ahead of his feet and over them
  release: { ahead: 13, up: 28 },
  lift: -2.6,
  gravity: 0.14,
  // one block: what a fanning moves a cloud toward the hero
  creep: 16,
  // a cloud grows this long before he fans it
  fanAfter: 24,
  shoveReach: 28,
  // hovering raiders go to stand in a cloud that lies this near to and far from the hero
  hide: [30, 100],
};
