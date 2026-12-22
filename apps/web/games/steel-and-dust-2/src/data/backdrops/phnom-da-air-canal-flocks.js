const beats = (name) => [0, 1, 2, 3].map((frame) => `${name}-${frame}`);
const WINGS = beats('canal-egret');
const FAR_WINGS = beats('canal-far-egret');

// egrets cross the sky once over the first half of the crossing, high over every roof and flying
// with the wind, each on a wing beat and a height of its own; later a few more, small and grey with
// distance, go the other way low over the far bank. All come in and leave over the screen's edges
const egret = (behind, row, phase) => ({ behind, row, phase });

const NEAR_FLOCK = {
  frames: WINGS,
  faces: 'left',
  period: 7,
  from: -70,
  to: 800,
  speed: 1,
  every: 1700,
  start: 20,
  fade: 0,
  parallax: 0.45,
  row: 54,
  followers: [egret(17, 47, 3), egret(38, 58, 5)],
};

const FAR_FLOCK = {
  frames: FAR_WINGS,
  faces: 'left',
  period: 9,
  from: 590,
  to: -40,
  speed: 0.42,
  every: 1700,
  start: 420,
  fade: 0,
  parallax: 0.2,
  row: 86,
  followers: [egret(13, 82, 4), egret(25, 87, 15), egret(39, 80, 22), egret(48, 84, 9)],
};

export const CANAL_FLOCKS = {
  ambient: { kind: 'swimmers', plane: 'back', swimmers: [NEAR_FLOCK, FAR_FLOCK] },
  fx: [...WINGS, ...FAR_WINGS],
};
