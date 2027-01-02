import { GROUND_Y } from '../config.js';

// the raiders' boats that are laid alongside the road (sim/hazards/bridge-boats.js): `seats` is how far
// along its deck each of its men stands, `bow` how far the picture goes on before the deck, `muster`
// how long it waits for more than two men, and one that `rides` throws foam whichever way it comes. The
// long-tail boats come up the Sangker under its bridge; the long one and the fan raft over the great lake
export const BRIDGE_BOAT_KINDS = {
  pbRaiders: {
    file: 'pb-raiders.png',
    width: 80,
    deckLeft: 28,
    topY: 30,
    seats: [26, 56],
    // the deck lies a hand over the river, whose line every drowned zone of the road shares
    deckY: GROUND_Y + 4,
    waterline: GROUND_Y + 12,
  },
  tsRaiderLong: {
    file: 'ts-raider-long.png',
    width: 102,
    deckLeft: 66,
    topY: 24,
    bow: 32,
    seats: [14, 42, 76],
    muster: 70,
    rides: true,
    deckY: GROUND_Y + 10,
    waterline: GROUND_Y + 21,
  },
  tsRaiderRaft: {
    file: 'ts-raider-raft.png',
    width: 70,
    deckLeft: 46,
    topY: 48,
    seats: [20, 52],
    rides: true,
    deckY: GROUND_Y + 8,
    waterline: GROUND_Y + 21,
  },
};

export const BRIDGE_BOATS = {
  // what a wave that names no boat of its own comes in
  kind: 'pbRaiders',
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
