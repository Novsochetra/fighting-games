// Beng Mealea's crossing, cut by concepts/stages/beng-mealea/scripts/bm_new_boats.py, and what
// breaks along its road (heap-prop-sprites.js has its fences and old spans)
export const BENG_MEALEA_SPRITES = {
  // the rope ferry's two landings, a lamp's flame burning on each; `ropeAt` is where its rope ends, on
  // the near one's post and on the far one's drum
  bmStageNear: {
    file: 'bm-stage-near.png',
    frameWidth: 119,
    frameHeight: 132,
    frames: 1,
    anchorX: 118,
    anchorY: 96,
    ropeAt: [112, 50],
    lights: [[89, 88]],
  },
  bmStageFar: {
    file: 'bm-stage-far.png',
    frameWidth: 97,
    frameHeight: 132,
    frames: 1,
    anchorX: 0,
    anchorY: 96,
    ropeAt: [34, 68],
    lights: [[88, 88]],
  },
  // a balk of old timber the water carries down the moat, low in it (its `anchorY`)
  bmDrift: {
    file: 'bm-drift.png',
    frameWidth: 72,
    frameHeight: 24,
    frames: 1,
    anchorX: 36,
    anchorY: 13,
  },
  // what the crossing's water throws up and who lives on it (`moat` in lake-washes.js), anchored as the
  // Tonle Sap's are, by scripts/bm_scene_crossing_wash.py
  bmWake: { file: 'bm-wake.png', frameWidth: 121, frameHeight: 17, anchorX: 119, anchorY: 12 },
  bmSpray: { file: 'bm-spray.png', frameWidth: 58, frameHeight: 22, anchorX: 52, anchorY: 18 },
  bmFish: {
    file: 'bm-fish.png',
    frameWidth: 26,
    frameHeight: 27,
    frames: 4,
    anchorX: 13,
    anchorY: 25,
  },
  bmBreakables: {
    file: 'bm-breakables.png',
    frameWidth: 48,
    frameHeight: 30,
    frames: 8,
    anchorX: 24,
    anchorY: 29,
  },
  // in the Rubble Field three of them once more: rolled over, prised open, tied shut
  bmFinds: {
    file: 'bm-breakables-field.png',
    frameWidth: 48,
    frameHeight: 30,
    frames: 8,
    anchorX: 24,
    anchorY: 29,
  },
  // the same kinds of things again, each another thing: bowls, a rack of cups, a basket of fruit, canes
  bmStores: {
    file: 'bm-breakables-stores.png',
    frameWidth: 48,
    frameHeight: 30,
    frames: 8,
    anchorX: 24,
    anchorY: 29,
  },
  // the raiders' ration box, the road's crate
  bmRation: {
    file: 'bm-ration.png',
    frameWidth: 24,
    frameHeight: 18,
    anchorX: 12,
    anchorY: 17,
  },
};
