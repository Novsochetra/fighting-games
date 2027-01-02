// where things of his are in each pose, as [ahead, up] from his feet, as ts_king_sheet.py measured them: his round
// window, the lamp in his belly, and what else a move needs there
const SPOTS = {
  'idle 0': { window: [0, 81], belly: [-5, 45] },
  'idle 1': { window: [0, 75], belly: [-5, 41] },
  'walk 0': { window: [0, 95], belly: [-7, 59] },
  'walk 1': { window: [0, 87], belly: [-6, 51] },
  'harpoon 0': { window: [-8, 82], belly: [-4, 46], lamp: [24, 94] },
  'harpoon 1': { window: [-1, 73], belly: [-12, 39], lamp: [37, 69] },
  'claw 0': { window: [1, 83], belly: [-7, 46] },
  'claw 1': { window: [15, 69], belly: [-7, 30] },
  'drill 0': { window: [12, 50], belly: [5, 21], lamp: [48, 29] },
  'drill 1': { window: [0, 69], belly: [-17, 39], lamp: [25, 48] },
  'drill 2': { window: [-6, 78], belly: [-9, 40], lamp: [45, 45] },
  'bombs 0': { window: [-3, 74], belly: [-12, 39], lamp: [19, 111] },
  'pressure 0': { window: [2, 80], belly: [-6, 45] },
  'hurt 0': { window: [-12, 93], belly: [-5, 48] },
  'ko 0': { window: [-12, 93], belly: [-5, 48] },
  'ko 1': { window: [-11, 70] },
  'asleep 0': { window: [0, 73], belly: [2, 48] },
};

export const kingSpots = ([strip, frame]) => SPOTS[`${strip} ${frame}`];

// the harpoon's muzzle, his claw as it is held up and where it comes down, the tip of his drill as he crouches, runs
// and is stuck, the box on his back and the two valves of his tanks
export const KING_AT = {
  muzzle: [87, 70],
  clawUp: [-69, 133],
  clawDown: [53, 0],
  drillReady: [104, 26],
  drillRuns: [78, 42],
  drillStuck: [81, 0],
  box: [19, 111],
  valves: [
    [-31, 140],
    [-54, 136],
  ],
};
