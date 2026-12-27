// the raiders' ox-carts in chase of the elephant, whole and gone over, in the shape of BOAT_KINDS; what each field is
// says preah-khan-boats.js. Their numbers come from pk_boats_cart.py and pk_boats_wreck.py

// over it goes, the same way from either side, on its tail or on its nose, and its ox is free and runs on
// out of sight
const cartWreck = (file, ox = 'ox-free.png') => ({
  file,
  density: 2,
  frameWidth: 230,
  width: 76,
  deckLeft: 12,
  topY: 28,
  cart: true,
  topples: { frames: 7, period: 5 },
  under: [
    {
      file: ox,
      frameWidth: 120,
      width: 76,
      deckLeft: -98,
      // it passes the bull on his far side
      topY: -56,
      flees: { frames: 16, stride: 3, speed: 2.4 },
    },
  ],
});

// drawn by an ox (`cart`): from either side it goes on to the right, never backward, and nobody strikes it;
// `leads` is how far its team runs on ahead of its stage
const OX_CART = {
  file: 'ox-cart.png',
  density: 2,
  frameWidth: 230,
  width: 76,
  deckLeft: 12,
  topY: 14,
  walks: 0,
  stands: { from: 16, frames: 8, period: 9 },
  cart: true,
  leads: 33,
  crew: 3,
  // clear of the deck it comes alongside by so much: behind it, its ox's nose short of the beast's hind leg, and
  // before the bull's head; `next`: one cart clear of the team of another, no further than a man leaps
  apart: { behind: 28, ahead: 28, next: 12 },
  speed: 2.2,
  calm: true,
  slow: true,
  moreWrecks: ['oxCartWreckOver'],
  shade: { sprite: 'pkCartShade', left: -16, under: -1 },
  gait: {
    frames: 16,
    stride: 3,
    feet: 72,
    puff: 'pkHoofPuff',
    trails: { sprite: 'pkWheelDust', at: [24, 84], every: 5 },
    down: 8,
    wide: 8,
    falls: [
      [0, 100],
      [4, 26],
      [8, 81],
      [12, 26],
    ],
  },
};

export const OX_CARTS = {
  oxCart: OX_CART,
  // sacks and baskets, and a brown ox five steps ahead of the cream one
  oxCartSacks: {
    ...OX_CART,
    file: 'ox-cart-sacks.png',
    stands: { ...OX_CART.stands, period: 11 },
    moreWrecks: ['oxCartSacksWreckOver'],
    gait: { ...OX_CART.gait, starts: 5 },
  },
  oxCartWreck: cartWreck('ox-cart-wreck.png'),
  oxCartWreckOver: cartWreck('ox-cart-wreck-over.png'),
  oxCartSacksWreck: cartWreck('ox-cart-sacks-wreck.png', 'ox-free-brown.png'),
  oxCartSacksWreckOver: cartWreck('ox-cart-sacks-wreck-over.png', 'ox-free-brown.png'),
};
