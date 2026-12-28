import { BOAT_KINDS } from '../../data/boats.js';

// a boat's niches are the homes of the soldiers she brings (sim/wall/going-home.js): their light flies
// back into them, so they go where she goes
export function placeNiches(boat) {
  const { niches, width } = BOAT_KINDS[boat.kind];
  boat.homes?.forEach((home, i) => {
    const middle = niches.middles[i];
    home.x = boat.x + (boat.side > 0 ? width - middle : middle);
    home.y = boat.y + niches.foot;
  });
}

export function withNiches(boat) {
  const { niches } = BOAT_KINDS[boat.kind];
  if (!niches) {
    return boat;
  }

  boat.homes = niches.middles.map(() => ({ state: 'empty', time: 0, facing: -boat.side }));
  placeNiches(boat);

  return boat;
}

export function takeNiche(boat, raider) {
  const home = boat.homes?.[boat.raiders.length - 1];
  if (home) {
    raider.home = Object.assign(home, { kind: raider.kind });
  }
}
