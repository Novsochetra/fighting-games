import { BOAT_DECK_Y, BOAT_KINDS, LAKE, downOf } from '../../data/boats.js';
import { addSplash } from '../summons/splashes.js';
import { takeDecks } from './boat-roofs.js';

// a poled boat with nobody left to keep her off fills over her stern: hull, roof and pole tip as one,
// the most by `tiltBy` of the way, and she slides under the silt till the tip of her bow is gone
const FOUNDER = { ticks: 44, tiltBy: 0.6, clear: 4, drift: 0.35 };

// how far the deck goes down for the highest thing on the tipped boat to be under water
const depthOf = (boat) =>
  BOAT_KINDS[downOf(boat.kind)].topY + LAKE.swell - BOAT_DECK_Y + FOUNDER.clear;

export function founder(game, boat) {
  if (boat.filled === undefined) {
    takeDecks(game, boat);
    boat.filled = 0;
  }

  boat.filled += 1;
  const share = Math.min(1, boat.filled / FOUNDER.ticks);

  boat.x += boat.side * FOUNDER.drift;
  boat.tilt = Math.min(1, share / FOUNDER.tiltBy);
  boat.sink = depthOf(boat) * share ** 1.5;
  boat.gone = share === 1;
  if (boat.gone) {
    addSplash(game, { x: boat.x + boat.width / 2, y: boat.y + 12 });
  }
}
