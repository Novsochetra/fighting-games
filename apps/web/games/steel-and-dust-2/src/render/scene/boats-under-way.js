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

// a raiders' boat comes in prow first; one poled off in sight goes stern first, its wake behind that
function headingOf({ state, side, away }) {
  if (state === 'sailingOff') {
    return away;
  }

  return side > 0 ? -1 : 1;
}

export const waterlineOf = ({ kind, y }) =>
  LAKE.swell - (BOAT_DECK_Y - y) + (BOAT_KINDS[kind]?.draught ?? 0);

export function wakePoints(boat, tick) {
  const facing = headingOf(boat);

  return {
    facing,
    bow: facing > 0 ? boat.x + boat.width + 14 : boat.x - 14,
    stern: facing > 0 ? boat.x - 6 : boat.x + boat.width + 6,
    flicker: (tick >> 3) & 1,
    waterline: waterlineOf(boat) + 1,
  };
}

const isSeen = (boat, cameraX) =>
  !boat.dry && onScreen(boat.x + boat.width / 2, cameraX, boat.width);

export const boatsOnScreen = ({ boats, cameraX }) => boats.filter((boat) => isSeen(boat, cameraX));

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
  // the stone boats lay their own water (bc-boats/)
  const wakes = (boat) => !BOAT_KINDS[boat.kind]?.ownWater && (sailing(boat) || isDrawnAlong(boat));

  return boats.filter((boat) => wakes(boat) && isSeen(boat, cameraX));
}

// a boat hauled over on a rope leaves a wake, and no wave at its bow, nor does one poled off
export const throwsSpray = (boat) => !BOAT_KINDS[boat.kind]?.calm && boat.state !== 'sailingOff';

// the lake the boat is on, as a road may have more than one, or the only one, before it is over it
export function lakeUnderBoat(water, boat) {
  const lakes = (water ?? []).filter((span) => span.lake && !span.dry);

  return lakes.find(({ from, to }) => boat.x + boat.width > from && boat.x < to) ?? lakes[0];
}

export const openWaterOf = ({ from, to }) => ({ from: from + PIER_END, to: to - PIER_END });

export function openWaterBetweenPiers(water, boat) {
  const lake = lakeUnderBoat(water, boat);

  return lake && openWaterOf(lake);
}
