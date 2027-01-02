// what the Siege Brute fires, throws and breaks (concepts/stages/ta-prohm/boss-2/scripts/brute_effects.py), painted going
// left. One pixel of them is as large as one of his own: they are drawn at SIEGE_FX_SIZE
export const SIEGE_FX_SIZE = 2;

const strip = (size, frames, ticks, anchor) => ({
  ...{ frameWidth: size[0], frameHeight: size[1], frames, ticks },
  ...{ anchorX: anchor[0], anchorY: anchor[1] },
});

export const SIEGE_BRUTE_FX_SPRITES = {
  // the floor that breaks open where a blow will fall, from its first crack to its fire (render/fx/fire-pit-mark.js)
  siegeMark: strip([47, 27], 8, 4, [24, 26]),
  siegeSmash: strip([92, 54], 6, 4, [45, 53]),
  // hung on the middle of his own feet, which is behind all of it
  siegeTrail: strip([82, 114], 4, 3, [129, 115]),
  siegeDust: strip([47, 22], 5, 4, [24, 21]),
  // its head lies on the anchor, its tail grows behind it
  siegeBullet: strip([47, 12], 4, 3, [4, 6]),
  siegeFlash: strip([65, 41], 4, 2, [64, 22]),
  siegeHit: strip([53, 29], 4, 3, [17, 14]),
  siegeBomb: strip([28, 25], 4, 4, [12, 13]),
  siegeBlast: strip([56, 49], 6, 4, [27, 48]),
  siegeWave: strip([53, 28], 4, 4, [27, 27]),
  siegeVent: strip([45, 54], 5, 5, [19, 53]),
  siegeSmoke: strip([53, 18], 4, 7, [27, 9]),
};
