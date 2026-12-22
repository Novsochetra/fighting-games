// Phnom Da's two crossings, cut by concepts/stages/phnom-da/scripts/pd_crossings.py: the rope ferry's
// landings and what the flood carries past it, and the rope bridge
export const CROSSING_SPRITES = {
  // the rope ferry's two landings; `ropeAt` is the wheel on the post its rope runs from
  pdStageNear: {
    file: 'pd-stage-near-lashed.png',
    frameWidth: 109,
    frameHeight: 100,
    anchorX: 108,
    anchorY: 68,
    lights: [[78, 33]],
    ropeAt: [99, 19],
  },
  pdStageFar: {
    file: 'pd-stage-far-lashed.png',
    frameWidth: 128,
    frameHeight: 100,
    frames: 4,
    period: 7,
    anchorX: 0,
    anchorY: 68,
    lights: [[90, 47]],
    ropeAt: [6, 19],
  },
  // what the flood carries down the old canal: a log, a snag and a dugout keel up, white water at
  // their leading ends; it goes by on the water before the ferry's hulls
  pdCanalDrift: {
    file: 'pd-drift-canal.png',
    frameWidth: 80,
    frameHeight: 36,
    frames: 3,
    anchorX: 38,
    anchorY: 29,
  },
  // the rope bridge, cut in the places it falls in (bridge-planks.js)
  pdBridge: {
    file: 'pd-bridge.png',
    frameWidth: 66,
    frameHeight: 84,
    frames: 32,
    anchorX: 33,
    anchorY: 30,
    places: 4,
  },
  pdWake: { file: 'pd-wake.png', frameWidth: 121, frameHeight: 17, anchorX: 119, anchorY: 12 },
  pdSpray: { file: 'pd-spray-curl.png', frameWidth: 58, frameHeight: 22, anchorX: 52, anchorY: 18 },
  pdEgret: {
    file: 'pd-egret.png',
    frameWidth: 23,
    frameHeight: 22,
    frames: 4,
    anchorX: 11,
    anchorY: 11,
  },
  pdFish: {
    file: 'pd-fish.png',
    frameWidth: 26,
    frameHeight: 27,
    frames: 4,
    anchorX: 13,
    anchorY: 25,
  },
};
