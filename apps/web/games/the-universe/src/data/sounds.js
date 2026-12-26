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
  scan: [39911, 1660],
};

export const LOOP_SPANS_MS = {
  wind: [300, 9000, true],
  jet: [9920, 3000, true],
  rain: [18160, 6000, true],
  sea: [24780, 12000, true],
  under: [37400, 12000, true],
};

export const SHIP_LOOP_SPANS_MS = {
  idle: [300, 8000, true],
  burn: [9150, 8000, true],
  rush: [18000, 8000, true],
  hover: [26850, 4000, true],
};

export const SHIP_CUE_SPANS_MS = {
  wake: [31400, 2900],
  surge: [34550, 2100],
  leap: [36900, 5000],
  liftOff: [42150, 5000],
  touchDown: [47400, 2900],
  warp: [50550, 7400],
};

// each song file has a quarter second of its other end on both sides, so the loop has no gap
const SONG_START = 250;

export const SONG_SPANS_MS = {
  'before-stars': [SONG_START, 32 * SECOND],
  drift: [SONG_START, 64 * SECOND],
  'first-steps': [SONG_START, 64 * SECOND],
  'full-sail': [SONG_START, (24 / 0.45) * SECOND],
  under: [SONG_START, 48 * SECOND],
};

export const STORY_SPANS_MS = {
  scenes: {
    nothing: [300, 9000],
    bang: [9600, 20750],
    dark: [30650, 20750],
    stars: [51700, 18250],
    galaxies: [70250, 18100],
    home: [88650, 15500],
    giant: [104450, 10400],
    dust: [115150, 22000],
    worlds: [137450, 21000],
  },
  narrator: {
    nothing: [300, 6920],
    bang: [7520, 12410],
    dark: [20230, 12360],
    stars: [32890, 9790],
    galaxies: [42980, 9690],
    home: [52970, 7350],
    giant: [60620, 8130],
    dust: [69050, 13700],
    worlds: [83050, 10390],
  },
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

export const START_SOUND = { isOn: true, music: 0.6, voice: 1, effects: 0.8 };
