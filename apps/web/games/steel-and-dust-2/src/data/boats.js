import { GROUND_Y } from '../config.js';
import { CANAL_BOATS } from './boats-canal.js';
import { MOAT_BOATS } from './boats-moat.js';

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
  // hauled over on its rope (`ropeAt`, its wheel on the sprite), so it goes at a pace of its own and
  // throws up no bow wave (`calm`)
  // its thatch roof over the fore half is a deck of its own (`roofs`: [from the deck's left end,
  // width, rise]), and a jump over it goes along with it (`carriesAir`)
  pdFerry: {
    file: 'pd-ferry-roofed.png',
    width: 112,
    deckLeft: 6,
    topY: 58,
    speed: 1,
    calm: true,
    ropeAt: [62, 12],
    lights: [[54, 21]],
    // and the rice sacks on its after deck are a step up to it
    roofs: [
      [66, 46, 40],
      [2, 30, 18],
    ],
    carriesAir: true,
    // its rope is heavy and wet: it falls off the wheel into the water, this far out, over a long
    // stretch (`render/scene/ferry-rope-hang.js`)
    rope: { hang: 720, reach: 150, under: 4 },
    // as the storm takes the sky only her lamp still lights her
    dusk: { kind: 'pdFerryDusk', toGo: [720, 290] },
  },
  pdFerryDusk: { file: 'pd-ferry-dusk.png', width: 112, deckLeft: 6, topY: 58 },
  ...CANAL_BOATS,
  ...MOAT_BOATS,
};

// a sinking boat is drawn as its own wreck, one that founders as she tips by the stern, and one they
// stand inside, once nobody does, as she floats empty
export const wreckOf = (kind) => `${kind}Wreck`;
export const downOf = (kind) => `${kind}Down`;
export const emptyOf = (kind) => `${kind}Empty`;

export const BOAT = {
  // world px a tick, a walk; a boat that has reached its mooring stays there
  speed: 0.65,
  // each boat pulls ahead and drops back on a swell of its own, so the gaps between them open and
  // close: the most its pace changes, and how fast it swells
  surge: 0.18,
  surgeRate: 0.012,
  // how fast a hauled boat's pace grows and falls, as a share of its own, and how far off its mooring
  // it starts to slow
  pullStep: 0.04,
  slowsIn: 45,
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
