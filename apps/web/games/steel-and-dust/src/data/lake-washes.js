// the pictures of what is thrown up on a lake and lives on it, by the color of its water: the Tonle
// Sap's clear blue at night, or a flood's ochre silt by day (a zone's `wash`), which nothing under
// its surface is seen through (`opaque`), whose foam lies along a hull in flecks (`flecks`)
const LAKE_WASHES = {
  clear: {
    wake: 'wake',
    spray: 'spray',
    fish: 'fish',
    egret: 'egret',
    splash: 'splash',
    foam: 'foam',
  },
  silt: {
    wake: 'pdWake',
    spray: 'pdSpray',
    fish: 'pdFish',
    egret: 'pdEgret',
    splash: 'siltSplash',
    foam: 'siltFoam',
    opaque: true,
    flecks: true,
    wakeAlpha: 0.85,
  },
};

export const washNamed = (wash) => LAKE_WASHES[wash ?? 'clear'];

export const washOf = (water) => washNamed((water ?? []).find((span) => span.lake)?.wash);
