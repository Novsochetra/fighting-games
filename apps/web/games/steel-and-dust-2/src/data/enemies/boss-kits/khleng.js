// The Kite Lord floats at the edge of his reach and vanishes in a whirl of dust when the hero
// closes in, as the Storm Djinn whose moves he borrows until his own are drawn. A clear sunset sky
// has no lightning, so he keeps none of the Djinn's thunder: his reach is the dust devil, his last
// stand a Kite Gale, three dust devils at once, and below half health his dust devil comes as two:
// the wind he rides turned on the hero
export const KHLENG_KIT = {
  movement: 'floater',
  close: { range: 44, moves: ['swipe', 'slam'] },
  skills: [{ move: 'dustDevil', range: [50, 400], chance: 0.035, cooldown: 420 }],
  ultimate: { move: 'kiteGale', below: 0.4, every: 1500 },
  phaseTwo: {
    below: 0.5,
    pace: 1.25,
    cooldown: 0.7,
    swaps: { dustDevil: 'dustDevils' },
  },
};
