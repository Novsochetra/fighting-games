import { VIEW_WIDTH } from '../../config.js';
import { BOAT_DECK_Y, BOAT_KINDS, LAKE } from '../../data/boats.js';
import { isConvoy } from '../../sim/hazards/boat-motion.js';

// a boat casting off from a pier, or coming in to one, throws its wake and spray on the water,
// never across the pier's deck, whose end runs this far out over the lake
const PIER_END = 20;

// spray is thin water over the hulls: it must not read as solid white
export const SPRAY_ALPHA = 0.8;

export const onScreen = (x, cameraX, margin) =>
  x > cameraX - margin && x < cameraX + VIEW_WIDTH + margin;

export function sailing(boat) {
  return isConvoy(boat)
    ? boat.sailing && boat.x < boat.mooring
    : !['docked', 'sinking', 'foundering'].includes(boat.state);
}

export function wakePoints(boat, tick) {
  const facing = boat.side > 0 ? -1 : 1;

  return {
    facing,
    bow: facing > 0 ? boat.x + boat.width + 14 : boat.x - 14,
    stern: facing > 0 ? boat.x - 6 : boat.x + boat.width + 6,
    flicker: (tick >> 3) & 1,
    waterline: LAKE.swell + 1 - (BOAT_DECK_Y - boat.y),
  };
}

const isSeen = (boat, cameraX) => onScreen(boat.x + boat.width / 2, cameraX, boat.width);

export function boatsUnderWay({ boats, cameraX }) {
  return boats.filter((boat) => sailing(boat) && isSeen(boat, cameraX));
}

// a poled boat lying astern of the deck it came for is drawn along with it as that sails on
const isDrawnAlong = (boat) =>
  boat.state === 'docked' &&
  boat.side < 0 &&
  Boolean(BOAT_KINDS[boat.kind].poled) &&
  sailing(boat.target);

export function boatsWithWakes({ boats, cameraX }) {
  return boats.filter((boat) => (sailing(boat) || isDrawnAlong(boat)) && isSeen(boat, cameraX));
}

// a boat hauled over on a rope leaves a wake, and no wave at its bow
export const throwsSpray = (boat) => !BOAT_KINDS[boat.kind]?.calm;

export function openWaterBetweenPiers(water) {
  const lake = (water ?? []).find((span) => span.lake);

  return lake && { from: lake.from + PIER_END, to: lake.to - PIER_END };
}
