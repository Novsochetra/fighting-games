import { pickSet } from '../../lib/objects.js';
import { layoutBatStream } from './bat-stream-layout.js';
import { layoutBossPlaces } from './boss-places.js';
import { layoutDeckDevils } from './deck-devils-layout.js';
import { layoutFaceHome } from './face-home.js';
import { layoutFlood } from './floods.js';
import { layoutPair } from './pair-layout.js';
import { layoutZoneTiles } from './tile-layout.js';
import { layoutSignal } from './signal-layout.js';
import { layoutWind } from './wind-layout.js';
import { layoutZoneLights } from './zone-lights.js';

// what a zone writes that needs no place on the road: `storm` ({ left, right }) is how many px of each
// end a boss's dust front covers (storm-front.js), `heroMargin` how far from the screen's edges the
// heroes are kept, `nameX` where on the screen the middle of its name stands, `footDust` its own strips of dust
// under feet (foot-dust.js), `burstLooks` its own bursts by the usual one's name (bursts.js), `litter` the
// spans, from its left wall, where fallen leaves lie to be thrown up, `roadGoesOn` that its gate stands past its
// boss's ground (road-goes-on.js)
const KEPT = [
  'dust',
  'footDust',
  'burstLooks',
  'litter',
  'ambience',
  'raiderBoat',
  'crateAt',
  'crateLow',
  'crateKind',
  'posted',
  'throwsDown',
  'storm',
  'looksOn',
  'heroMargin',
  'nameX',
  'gallop',
  'crate',
  'keepsIn',
  'soldiersGoHome',
  'roadGoesOn',
];

// lists of places in a zone: how far its boss may go (`bossBounds`), and what stands behind the road
// and still stops the Ap's hair (`pillars`, ap-lash.js)
const PLACES = ['bossBounds', 'pillars'];

const placesOf = (spec, left) =>
  Object.fromEntries(
    PLACES.filter((key) => spec[key]).map((key) => [key, spec[key].map((at) => left + at)]),
  );

// where a zone's scenery takes over from the last one's (`sceneFrom`), if not half way along the road between them
const sceneExtras = ({ sceneFrom }, left) =>
  sceneFrom === undefined ? {} : { sceneFrom: left + sceneFrom };

const placeOf = (place, left) => ({ ...place, x: left + place.at });

const onTheRoad = (places, left) =>
  Object.fromEntries(Object.entries(places).map(([name, at]) => [name, left + at]));

// what comes at a zone's boats, what passes over them (`wingShadow`: { at, to }, wing-shadow.js), and who
// turns on a boss's deck
const boatExtras = ({ dustDevils, wingShadow, turnRaiders }, left) => ({
  ...(dustDevils && { dustDevils: layoutDeckDevils(dustDevils, left) }),
  ...(wingShadow && { wingShadow: onTheRoad(wingShadow, left) }),
  ...(turnRaiders && { turnRaiders: turnRaiders.map(([kind, at]) => [kind, left + at]) }),
});

const bossExtras = (spec, left) => ({
  ...layoutBossPlaces(spec, left),
  ...layoutSignal(spec, left),
  ...(spec.pedestal && { pedestal: placeOf(spec.pedestal, left) }),
  ...(spec.lookout && { lookout: placeOf(spec.lookout, left) }),
  ...(spec.pair && { pair: layoutPair(spec.pair, left) }),
});

export function zoneExtras(spec, left) {
  return {
    ...pickSet(spec, KEPT),
    ...placesOf(spec, left),
    ...sceneExtras(spec, left),
    ...(spec.tiles && { tiles: layoutZoneTiles(spec, { left }) }),
    ...(spec.lights && { lights: layoutZoneLights(spec.lights, left) }),
    ...(spec.wind && { wind: layoutWind(spec.wind, left) }),
    ...(spec.batStream && { batStream: layoutBatStream(spec.batStream, left) }),
    ...(spec.flood && { flood: layoutFlood(spec.flood, left) }),
    ...boatExtras(spec, left),
    ...bossExtras(spec, left),
    ...layoutFaceHome(spec, left),
  };
}
