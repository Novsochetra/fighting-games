// the old canal: the sky turns from pewter to storm over one slow crossing. Every column of the
// layers is the screen's own with the ferry at the near stage; `ripple` starts at each waterline

const CUT = 1302;

const laid = (name, parallax, shiftX, extra = {}) => ({
  name,
  parallax,
  anchor: 'zone',
  shiftX,
  once: true,
  ...extra,
});

const water = (top, period = 90) => ({ ripple: { top, amount: 1, period } });

// its lamps are laid over the silt, so their light lies broken on the water under them
const BANK = { parallax: 0.2, shiftX: -107, foot: 166, order: 0.31 };
const NEAR = { parallax: 0.5, shiftX: -150, foot: 181, order: 0.505 };

// a lamp is lit as the ferry comes on: a strip over its layer, from that strip's column, in front of
// the storm's veils, so its light carries through the rain
const lamp = ({ parallax, shiftX, foot, order }, [name, column, from]) =>
  laid(`canal-lamp-${name}`, parallax, shiftX + column, {
    order,
    fadeIn: [from, from + 12],
    ride: false,
    ...water(foot),
  });

const BANK_LAMPS = [
  ['small', 287, -60],
  ['thatch-a', 371, 130],
  ['jetty', 442, 230],
  ['thatch-b', 407, 330],
  ['red', 603, 490],
  ['gable-a', 635, 780],
  ['gable-b', 648, 850],
];
const HOME_LAMPS = [
  ['awning-b', 860, 560],
  ['awning-a', 843, 600],
  ['outlier', 717, 180],
  ['outlier-eave', 706, 300],
  ['outlier-room', 757, 640],
  ['home-a', 869, -60],
  ['home-b', 899, 690],
];

export const CANAL_SCENE = {
  plate: { name: 'sky-rain', parallax: 0.03, shiftX: -12 },
  grade: { multiply: ['slate', 0.08], fadeOver: 960 },
  layers: [
    // the storm's shade on the sky, thinning again as he lands, for the village's own begins there
    laid('canal-gloom', 0.04, -28, { order: 0.05, fadeIn: [260, 760], fadeOut: [940, 1290] }),
    laid('canal-far', 0.08, -43, { fade: true, ...water(148, 110) }),
    // the hill comes nearer: larger, while the front hides the change
    laid('canal-hill', 0.08, -43, {
      fade: true,
      order: 0.085,
      fadeIn: [440, 600],
      ...water(149, 110),
    }),
    // the fields' silt colours all of the water, the sky's pewter left open in it
    laid('canal-ochre', 0.08, -43, { fade: true, order: 0.088, ...water(147, 100) }),
    // the straw break lies on the far water under it, till the slate has taken the sky
    laid('canal-sheen', 0.04, -28, { order: 0.09, fadeOut: [90, 350], ...water(147, 100) }),
    // torn cloud runs before the storm, low over the hill
    { name: 'canal-scud', parallax: 0.05, anchor: 'zone', drift: 0.14, order: 0.06, fade: true },
    // the storm's shelf of cloud comes over from behind, its rain hanging from it, and has the sky by
    // the time the landing is near
    laid('canal-shelf', -0.95, -1263, { order: 0.07, fadeOut: [1130, 1290], ride: false }),
    // the far palms and bamboo bend before the wind, just behind the bank
    laid('canal-bank-sway', BANK.parallax, BANK.shiftX, {
      order: 0.199,
      ride: false,
      plume: { foot: 156, lean: -23, period: 190 },
    }),
    laid('canal-bank', BANK.parallax, BANK.shiftX, {
      ride: false,
      // the fields' water falls through the breached dike
      flow: { name: 'canal-breach', x: 266, y: 140, frames: 4, period: 7 },
      ...water(BANK.foot),
    }),
    // its leading edge comes over the water from behind as the ferry goes on, and passes it
    laid('canal-squall', -0.89, -1192, { order: 0.22 }),
    {
      name: 'rain-curtain',
      parallax: 0.07,
      anchor: 'zone',
      drift: 0.2,
      order: 0.21,
      fadeIn: [420, 1500],
      fade: true,
    },
    // gusts: veils of heavier rain swept over the water before the wind, once the storm is on it
    {
      name: 'canal-gusts',
      parallax: 0.6,
      anchor: 'zone',
      drift: 1.4,
      order: 0.55,
      fadeIn: [380, 700],
      fade: true,
    },
    ...BANK_LAMPS.map((one) => lamp(BANK, one)),
    laid('canal-silt', 0.34, -120, { order: 0.3, ...water(163, 70) }),
    laid('canal-near', NEAR.parallax, NEAR.shiftX, {
      ride: false,
      // the lift net swings and drips
      flow: { name: 'canal-net', x: 367, y: 119, frames: 12, period: 13 },
      ...water(NEAR.foot, 70),
    }),
    ...HOME_LAMPS.map((one) => lamp(NEAR, one)),
    // the outlying house's hearth: the rain beats its smoke down to the lee in short puffs
    laid('canal-smoke', NEAR.parallax, NEAR.shiftX + 723, {
      order: 0.498,
      ride: false,
      flow: { name: 'canal-puffs', x: 0, y: 76, frames: 14, period: 9 },
    }),
    // the banana by the landing and the near palms bend in the storm's wind, just behind the near
    // layer's houses
    laid('canal-near-sway', NEAR.parallax, NEAR.shiftX, {
      order: 0.499,
      ride: false,
      flow: { name: 'canal-banana', x: 814, y: 108, frames: 6, period: 14 },
      plume: { foot: 178, lean: -20, period: 170 },
    }),
    laid('grove-landing', 1, CUT - 160, { uncut: true, order: 2, ride: false }),
  ],
  cutAt: CUT,
  fronts: [
    laid('canal-front', 1.25, -300, { uncut: true }),
    // the reeds and grass before the eye bend right in the storm's wind, their tips the most
    laid('canal-front-reeds', 1.25, -300, {
      uncut: true,
      plume: { foot: 216, lean: -150, sway: 12, period: 150 },
    }),
  ],
  ambient: [],
};
