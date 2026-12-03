import { GROUND_Y } from '../config.js';

// the lake on the Tonle Sap road: its surface shows a little under the road's own level, so a
// boat's hull sits in it and a body that falls off a deck goes under in sight; a fall costs what a
// fall in a moat does (moat.js)
export const LAKE = {
  level: GROUND_Y + 12,
  // the water's surface, painted behind the boats, and its near swell, painted see-through in
  // front of them at their waterline, where their hulls throw foam and their reflections fall
  surface: GROUND_Y + 2,
  swell: GROUND_Y + 12,
};

// the boats' decks: as wide as a fighter walks on, starting `deckLeft` columns into the sprite, on
// its row `topY`. A sprite is drawn one pixel to one world pixel, like the road's paintings
// (assets/sprites/boats/), its prow to the right; the raiders' boat from the right is turned round
export const BOAT_KINDS = {
  // its frame runs 3 px further left than its painting, for the stern curl the painting cut off
  longboat: { file: 'longboat.png', width: 168, deckLeft: 19, topY: 40 },
  ferry: { file: 'ferry.png', width: 112, deckLeft: 4, topY: 20 },
  speedboat: { file: 'speedboat.png', width: 88, deckLeft: 44, topY: 37 },
  speedboatWreck: { file: 'speedboat-wreck.png', width: 88, deckLeft: 44, topY: 37 },
};

export const BOAT = {
  // world px a tick, a walk; a boat that has reached its mooring stays there
  speed: 0.65,
  // each boat pulls ahead and drops back on a swell of its own, so the gaps between them open and
  // close: the most its pace changes, and how fast it swells
  surge: 0.18,
  surgeRate: 0.012,
  // the raiders' engine boat races in from off the screen and slows to come alongside
  raceSpeed: 3,
  dockSlow: 40,
  // it waits alongside with nobody on board this long before it turns and goes
  emptyWait: 40,
  // the convoy's boats never close up nearer than this, nor drift further apart than a jump
  minGap: 12,
  maxGap: 44,
  offScreen: 40,
};

// a deck is level with the road, so the hero walks off the bank onto a moored boat; the raiders'
// engine boats come alongside in a lane just beyond the convoy, their decks a step higher, so they
// are seen beside it and their raiders step down onto it
export const BOAT_DECK_Y = GROUND_Y;
export const RAIDER_LANE = 6;
