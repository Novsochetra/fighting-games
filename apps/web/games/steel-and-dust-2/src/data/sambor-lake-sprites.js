// Sambor Prei Kuk's own landings, egret and road props, made by its scripts in
// concepts/stages/sambor-prei-kuk/scripts/ and drawn as the lake's are (lake-sprites.js)
export const SAMBOR_LAKE_SPRITES = {
  // the landings: the near stage's deck ends on the water, the far jetty's begins there
  spStageNear: {
    file: 'sp-stage-near.png',
    frameWidth: 97,
    frameHeight: 101,
    anchorX: 96,
    anchorY: 62,
    lights: [[87, 22]],
    flames: [[87, 29]],
  },
  spStageFar: {
    file: 'sp-stage-far.png',
    frameWidth: 50,
    frameHeight: 101,
    anchorX: 0,
    anchorY: 62,
    lights: [],
  },
  spWake: { file: 'sp-wake.png', frameWidth: 84, frameHeight: 9, anchorX: 82, anchorY: 5 },
  spEgret: {
    file: 'sp-egret.png',
    frameWidth: 23,
    frameHeight: 22,
    frames: 4,
    anchorX: 11,
    anchorY: 11,
  },
  // two frames each: a water jar, a crate, a basket of bricks, rice sacks, a
  // resin pot and a rack of gourds
  spBreakables: {
    file: 'sambor-prei-kuk-breakables.png',
    frameWidth: 48,
    frameHeight: 34,
    frames: 12,
    anchorX: 24,
    anchorY: 33,
  },
  // the raiders' palisade between its two posts, a lantern on the near one
  spFence: {
    file: 'sambor-prei-kuk-fence.png',
    frameWidth: 63,
    frameHeight: 58,
    frames: 3,
    anchorX: 31,
    anchorY: 57,
  },
  // a loose length of the rope bridge, its hand rope over the feet
  spPlanks: {
    file: 'sambor-prei-kuk-planks.png',
    frameWidth: 66,
    frameHeight: 48,
    frames: 3,
    anchorX: 33,
    anchorY: 25,
  },
};
