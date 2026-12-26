// what the False Naga throws up out of its pools and sends across the paving, two pixels of each strip to
// a world pixel; the anchor is on the stones, on the water's line, or in the middle of what flies
// (np_false_naga_{water,shot,drone}.py in concepts/stages/neak-pean/scripts)
export const FALSE_NAGA_FX_SPRITES = {
  falseNagaWave: {
    frameWidth: 160,
    frameHeight: 56,
    frames: 6,
    ticks: 4,
    anchorX: 112,
    anchorY: 52,
  },
  // it bursts up (0-1), stands (2-5), breaks (6-7), falls (8-9) and runs off (10-11)
  falseNagaColumn: {
    frameWidth: 92,
    frameHeight: 136,
    frames: 12,
    ticks: 3,
    anchorX: 46,
    anchorY: 134,
  },
  // what the blades throw up as they come down on the stones
  falseNagaSmack: {
    frameWidth: 188,
    frameHeight: 76,
    frames: 6,
    ticks: 4,
    anchorX: 94,
    anchorY: 72,
  },
  // the game's own splash in its water, frayed at its foot
  falseNagaSplash: {
    frameWidth: 124,
    frameHeight: 80,
    frames: 7,
    ticks: 3,
    anchorX: 62,
    anchorY: 76,
  },
  // the stones where its water will stand up: wet (0-1), boiling (2-3), the first of it up (4)
  falseNagaTell: { frameWidth: 72, frameHeight: 48, frames: 5, ticks: 4, anchorX: 36, anchorY: 47 },
  falseNagaPuddle: {
    frameWidth: 72,
    frameHeight: 18,
    frames: 1,
    ticks: 1,
    anchorX: 36,
    anchorY: 11,
  },
  // the lake's face over it as it swims
  falseNagaRing: { frameWidth: 48, frameHeight: 20, frames: 3, ticks: 6, anchorX: 24, anchorY: 14 },
  // the foam round the coil in open water: the half behind it (0-3), then the half before it (4-7)
  falseNagaFoam: {
    frameWidth: 124,
    frameHeight: 18,
    frames: 8,
    ticks: 9,
    anchorX: 62,
    anchorY: 13,
  },
  falseNagaPlop: { frameWidth: 48, frameHeight: 38, frames: 5, ticks: 4, anchorX: 24, anchorY: 34 },
  // it runs off to the right of what broke it
  falseNagaGush: { frameWidth: 76, frameHeight: 44, frames: 4, ticks: 5, anchorX: 4, anchorY: 42 },
  // the pool that lifts it, anchored in the hollow its coil sits in
  falseNagaSwell: {
    frameWidth: 128,
    frameHeight: 156,
    frames: 4,
    ticks: 5,
    anchorX: 64,
    anchorY: 44,
  },
  // four strokes as it flies level (0-3), then it leaps up (4) and dives (5)
  falseNagaDrone: {
    frameWidth: 92,
    frameHeight: 60,
    frames: 6,
    ticks: 5,
    anchorX: 46,
    anchorY: 30,
  },
  // a plate of it goes off in fire that turns to smoke, small and large (np_false_naga_fire.py)
  falseNagaFlash: {
    frameWidth: 79,
    frameHeight: 96,
    frames: 7,
    ticks: 4,
    anchorX: 39,
    anchorY: 60,
  },
  falseNagaFire: { frameWidth: 79, frameHeight: 96, frames: 7, ticks: 4, anchorX: 39, anchorY: 60 },
  // plates and cables flying out of the middle of that fire, and the last of them falling
  // (np_false_naga_burst.py)
  falseNagaBurst: {
    frameWidth: 120,
    frameHeight: 120,
    frames: 4,
    ticks: 4,
    anchorX: 60,
    anchorY: 60,
  },
  // boiling water round a hot heart, level (0-3) and as it falls (4-7): the first of each is the shot as
  // it leaves the jaw, the others a loop
  falseNagaShot: { frameWidth: 80, frameHeight: 76, frames: 8, ticks: 3, anchorX: 65, anchorY: 49 },
  falseNagaShotBurst: {
    frameWidth: 72,
    frameHeight: 64,
    frames: 4,
    ticks: 5,
    anchorX: 37,
    anchorY: 62,
  },
  // one vent blows off, a hard jet that thins into wisps; one goes on breathing; and the same jet laid flat
  // over the stones (np_false_naga_blow.py)
  falseNagaBlow: {
    frameWidth: 94,
    frameHeight: 110,
    frames: 7,
    ticks: 4,
    anchorX: 26,
    anchorY: 110,
  },
  falseNagaSteam: {
    frameWidth: 94,
    frameHeight: 110,
    frames: 5,
    ticks: 5,
    anchorX: 26,
    anchorY: 110,
  },
  falseNagaJet: { frameWidth: 110, frameHeight: 94, frames: 6, ticks: 3, anchorX: 0, anchorY: 67 },
  // the whole of it through the lake, four steps of its swimming wave (np_false_naga_lake.py)
  falseNagaDeep: {
    frameWidth: 224,
    frameHeight: 64,
    frames: 4,
    ticks: 7,
    anchorX: 112,
    anchorY: 32,
  },
  // it comes about in a hairpin, painted as it turns to the left
  falseNagaTurn: {
    frameWidth: 264,
    frameHeight: 84,
    frames: 3,
    ticks: 3,
    anchorX: 132,
    anchorY: 58,
  },
  // the paving's end torn out where a slab stood, and the pool in it running out down the face: the
  // left end (0-3), then the right (4-7), by np_zone_island_breach.py
  isleBreach: { frameWidth: 104, frameHeight: 80, frames: 8, ticks: 8, anchorX: 52, anchorY: 6 },
};
