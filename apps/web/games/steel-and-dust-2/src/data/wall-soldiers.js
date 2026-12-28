// how each part of the way out of the stone and back into it goes, as [part, ticks] in order
export const WAKING = [
  ['seam', 64],
  ['half', 16],
  ['whole', 12],
  ['lean', 20],
  ['step', 13],
  ['land', 20],
  ['rise', 9],
];

export const YIELDING = [
  ['reel', 10],
  ['kneel', 14],
  ['bow', 46],
  ['light', 44],
  ['flight', 34],
  ['settled', 16],
];

// for one nobody has beaten; one whose place is out of his way goes as light
export const LEAVING = [
  ['lower', 34],
  ['walk', 420],
  ['climb', 13],
  ['back', 36],
];

export const partTicks = (parts, name) => parts.find(([part]) => part === name)[1];

// the part `time` ticks in, how long it has lasted and how much of it is done; null once all are over
export function partAt(parts, time) {
  let since = time;
  for (const [name, ticks] of parts) {
    if (since < ticks) {
      return { name, since, share: since / ticks };
    }

    since -= ticks;
  }

  return null;
}

// where the soldiers' eyes are while they stand in the wall, in world pixels ahead of and over the feet
export const WALL_EYES = {
  stonespear: { ahead: 1, up: 31 },
  stoneshield: { ahead: 1, up: 27 },
  stonedrum: { ahead: 1, up: 28 },
};

export const WALL_STEP = {
  // how far out from the wall's foot he comes down, and how high he goes on the way
  out: 16,
  hop: 5,
  // a place this near the screen's edge is not seen well enough to wake
  margin: 20,
  // he walks home only this far, and only on a level road
  home: 150,
  level: 26,
  pace: 0.8,
};

export const DRUM = {
  // raiders of stone this near the drummer hear his beat and are quick for this long
  reach: 190,
  quick: 170,
  speed: 1.55,
  // a beat every so often, and one more soldier from the wall on every `calls`-th
  every: 74,
  calls: 4,
  // with this many soldiers standing (himself too) he calls nobody
  most: 4,
  // he keeps this far from the hero
  apart: 96,
};
