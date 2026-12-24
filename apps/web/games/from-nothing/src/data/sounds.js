const SECOND = 1000;

export const SOUND_FOLDER = 'assets/sound/';

export const CUE_SPANS_MS = {
  tick: [50, 30],
  press: [200, 90],
  open: [410, 1200],
  close: [1730, 960],
  note: [2810, 1975],
  life: [4905, 4140],
  blow: [9165, 3600],
  cold: [12885, 3980],
  play: [16985, 1210],
  pause: [18315, 1210],
  step1: [19645, 130],
  step2: [19895, 130],
  step3: [20145, 130],
  step4: [20395, 130],
  jump: [20645, 300],
  land: [21065, 740],
  ignite: [21925, 700],
  splashIn: [22745, 1761],
  splashOut: [24626, 1554],
  stroke: [26300, 562],
  lamp: [26981, 400],
  takeOff: [27501, 3800],
  touchDown: [31421, 2600],
  warp: [34141, 5650],
  bang: [39911, 6600],
  scan: [46631, 1660],
};

export const LOOP_SPANS_MS = {
  wind: [300, 9000, true],
  jet: [9920, 3000, true],
  engine: [13540, 4000, true],
  rain: [18160, 6000, true],
  sea: [24780, 12000, true],
  under: [37400, 12000, true],
};

// each song file has a quarter second of its other end on both sides, so the loop has no gap
const SONG_START = 250;

export const SONG_SPANS_MS = {
  drift: [SONG_START, 64 * SECOND],
  'first-steps': [SONG_START, 64 * SECOND],
  'full-sail': [SONG_START, (24 / 0.45) * SECOND],
  under: [SONG_START, 48 * SECOND],
};

export const MOMENT_CUES = {
  life: 'life',
  plant: 'life',
  air: 'life',
  animal: 'life',
  hit: 'blow',
  fire: 'blow',
  end: 'blow',
  ice: 'cold',
  sea: 'splashIn',
};

export const START_SOUND = { isOn: true, music: 0.6, effects: 0.8 };
