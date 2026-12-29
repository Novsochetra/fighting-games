import { GROUND_Y } from '../config.js';

// the raiders' long-tail boats under the bridge over the Sangker (sim/hazards/bridge-boats.js): a
// pair of men to a boat, `seats` how far along its deck each stands
export const BRIDGE_BOAT_KINDS = {
  pbRaiders: { file: 'pb-raiders.png', width: 80, deckLeft: 28, topY: 30, seats: [26, 56] },
};

export const BRIDGE_BOATS = {
  kind: 'pbRaiders',
  // the deck lies a hand over the river, whose line every drowned zone of the road shares
  deckY: GROUND_Y + 4,
  waterline: GROUND_Y + 12,
  // it waits off the screen for its second man, comes on fast and slows as it is laid alongside
  muster: 34,
  speed: 2.6,
  slow: 44,
  offScreen: 24,
  // its men leap up one after the other, clear of the floor's edge by `over`
  first: 16,
  between: 22,
  over: 22,
  // and it goes off the way it came, empty
  wait: 50,
  leave: 1.8,
};
