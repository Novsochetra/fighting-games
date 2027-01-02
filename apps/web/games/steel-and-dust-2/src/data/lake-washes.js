import { WORLD_SIZE } from './fx-sprites.js';

// the pictures of what is thrown up on a lake and lives on it, by the color of its water: the Tonle
// Sap's clear blue at night, or a zone's `wash`: a flood's ochre silt by day, which nothing under its
// surface is seen through (`opaque`), whose foam lies along a hull in flecks (`flecks`), an old moat's
// still teal by day, where no fish leaps and the egrets fly at their own height (`flockY`) in a line
// drawn out as far as they ask (`flockStep`), a moat, a pool that keeps `still`, where none leaps either, or
// one under a grey sky (`grey`), whose splash is painted at the game's own pixels (`splashScale`)
const CLEAR = {
  wake: 'wake',
  spray: 'spray',
  fish: 'fish',
  egret: 'egret',
  splash: 'splash',
  foam: 'foam',
};

const LAKE_WASHES = {
  clear: CLEAR,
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
  teal: {
    ...CLEAR,
    wake: 'spWake',
    fish: null,
    egret: 'spEgret',
    splash: 'spMoatSplash',
    flockY: [84, 90],
    flockStep: [26, 7],
  },
  still: { ...CLEAR, fish: null, splash: 'pkMoatSplash' },
  grey: { ...CLEAR, fish: null, splash: 'kingSplash', splashScale: WORLD_SIZE },
  // Beng Mealea's moat by day: gold on jade. The egrets over it are its scene's own (`egrets: false`)
  moat: {
    wake: 'bmWake',
    spray: 'bmSpray',
    fish: 'bmFish',
    splash: 'bmSplash',
    foam: 'bmFoam',
  },
  // Neak Pean's lake by day, clear jade: a hull is seen itself under its line (`seenInto`) in place of
  // its mirror, and the wave and the foam its boats throw up are the Gallop's own
  // (scene/gallop/raiders-wash.js), as its egrets are its scene's
  jade: { fish: 'npFish', splash: 'jadeSplash', foam: 'jadeFoam', seenInto: true },
};

export const washNamed = (wash) => LAKE_WASHES[wash ?? 'clear'];

export const washOf = (water) =>
  washNamed((water ?? []).find((span) => span.lake && !span.dry)?.wash);
