const EGRETS = [0, 1, 2].map((frame) => `dress/village/roof-egret-${frame}`);
const egrets = (order) => order.map((frame) => EGRETS[frame]);

// they stand on the back house's ridge, so they move with its layer
const FAR = 0.45;

// drawn over every back layer, they wait until the landing's shade tree has moved off the ridge
const PAST_TREE = [-156, -140];

const DRIPS = [16, 31, 52, 66, 94, 118, 137, 166];

const drips = DRIPS.map((x, i) => ({
  frames: ['eave-0'],
  x,
  y: 104,
  parallax: FAR,
  alpha: 0.34,
  phase: i * 17,
  fall: { to: 148, speed: 2.6 },
}));

// what lives on the big back house: two egrets sitting the rain out on its ridge, the rain off its eave
export const VILLAGE_FAR = {
  kind: 'loops',
  plane: 'back',
  loops: [
    {
      frames: egrets([0, 0, 0, 2, 2, 0, 0, 1, 1, 1, 1, 0]),
      x: 66,
      foot: 55,
      parallax: FAR,
      period: 31,
      comesOn: PAST_TREE,
    },
    {
      frames: egrets([1, 1, 1, 1, 1, 0, 2, 0, 1, 1]),
      x: 80,
      foot: 55,
      parallax: FAR,
      period: 37,
      comesOn: PAST_TREE,
    },
    ...drips,
  ],
};

export const VILLAGE_FAR_FX = EGRETS;
