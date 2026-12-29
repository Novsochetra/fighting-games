import { GROUND_Y } from '../config.js';
import { BANTEAY_CHHMAR_BOATS } from './boats-banteay-chhmar.js';
import { CANAL_BOATS } from './boats-canal.js';
import { MOAT_BOATS } from './boats-moat.js';
import { BRIDGE_BOAT_KINDS } from './bridge-boats.js';
import { GALLOP_BOATS } from './gallop-boats.js';
import { PREAH_KHAN_BOATS } from './preah-khan-boats.js';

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

// a dry lake (`dry` on the zone) has a bed in its place, drawn this high over the road's line: what
// falls off a deck ends in the dust there
export const DRY_BED = { level: GROUND_Y - 6 };

// what it throws on the water is painted in the moat's own inks (`likeness`), never its hull mirrored.
// The old stones stand between the far lane and the raft: it lies this side of them, its deck a row
// over the raft's (`lane`) and its foot as deep in the water (`draught`, rows under the lake's swell)
const DUGOUT = {
  width: 88,
  lane: 1,
  draught: 7,
  deckLeft: 2,
  topY: 34,
  poled: true,
  bowOver: 4,
  sailsOff: true,
  likeness: true,
};

// their likeness on the near water, and what they throw on it from `inset` columns inside their ends, as those are
// raised out of it (`render/scene/boat-mirrors.js`)
const mirrorOf = (hull) => ({ hull, bow: 'bmDugoutBow', wake: 'bmDugoutWake', inset: 9 });

// the boats' decks: as wide as a fighter walks on, starting `deckLeft` columns into the sprite, on
// its row `topY`. A sprite is drawn one pixel to one world pixel, like the road's paintings
// (assets/sprites/boats/), its prow to the right; the raiders' boat from the right is turned round.
// One the heroes cross on may take the swell on its own (`surge`), or go by whole world pixels, the
// screen with it, so that nobody aboard trembles (`steady`); wait for every hero, and for an ultimate
// (`waitsForAll`); and ring as it waits and call out as it leaves and lands (`calls`). A raider's leap
// for a `slow` deck is thrown to where it will be, and one that keeps `apart` lies clear of the deck it
// makes for, `behind` and `ahead`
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
  // Beng Mealea's work raft, hauled over on its rope (`ropeAt`, its pulley on the sprite): it goes at a
  // pace of its own and throws up no bow wave (`calm`), and a jump over it goes along (`carriesAir`)
  bmRaft: {
    file: 'bm-raft.png',
    width: 144,
    deckLeft: 2,
    topY: 57,
    speed: 1,
    calm: true,
    ropeAt: [83, 10],
    carriesAir: true,
    likeness: true,
    // the carved stones roped on its stern, up which a hero gets over a balk that sweeps the deck, and
    // the boards tied in a stack toward its bow
    roofs: [
      [10, 27, 24],
      [96, 30, 16],
    ],
    // its rope is light: it hangs in one bow however long it is (`slack`), behind all that stands in
    // the moat (`behind`), in inks of its own (`render/scene/ferry-rope-hang.js`)
    rope: { slack: 1.5, behind: true, inks: 'moat' },
  },
  // the raiders' dugouts there go as they came, in sight till the screen's edge (`sailsOff`)
  bmDugout: { file: 'bm-dugout.png', ...DUGOUT, mirror: mirrorOf('bmDugoutMirror') },
  bmDugoutWreck: { file: 'bm-dugout-wreck.png', width: 88, deckLeft: 4, topY: 5 },
  bmDugoutOld: { file: 'bm-dugout-old.png', ...DUGOUT, mirror: mirrorOf('bmDugoutOldMirror') },
  bmDugoutOldWreck: { file: 'bm-dugout-old-wreck.png', width: 88, deckLeft: 4, topY: 5 },
  bmDugoutMirror: { file: 'bm-dugout-mirror.png', width: 88, frames: 4 },
  bmDugoutOldMirror: { file: 'bm-dugout-old-mirror.png', width: 88, frames: 4 },
  bmDugoutBow: { file: 'bm-dugout-bow.png', width: 20, frames: 4 },
  bmDugoutWake: { file: 'bm-dugout-wake.png', width: 70, frames: 3 },
  ...GALLOP_BOATS,
  ...PREAH_KHAN_BOATS,
  ...BANTEAY_CHHMAR_BOATS,
  ...BRIDGE_BOAT_KINDS,
};

// a sinking boat is drawn as its own wreck, one that founders as she tips by the stern, and one they
// stand inside, once nobody does, as she floats empty
export const wreckOf = (kind) => `${kind}Wreck`;
export const downOf = (kind) => `${kind}Down`;
export const emptyOf = (kind) => `${kind}Empty`;
// one that `breaks` is shown with its back broken first, till it is so many px down
export const breakOf = (kind) => `${kind}Break`;

// a kind may go over in more ways than one, by turns, so that two wrecks are not alike
export const wrecksOf = (kind) => [wreckOf(kind), ...(BOAT_KINDS[kind].moreWrecks ?? [])];

// nobody left on the bank could catch up a boat that is the only one on its lake
export const crossesAlone = (kinds) =>
  kinds.length === 1 && Boolean(BOAT_KINDS[kinds[0]].waitsForAll);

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
