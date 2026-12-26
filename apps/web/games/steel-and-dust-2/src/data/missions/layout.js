import { VIEW_WIDTH } from '../../config.js';
import { lastOf } from '../../lib/lists.js';
import { pickSet } from '../../lib/objects.js';
import { layoutExits, reachedByRide } from './exits.js';
import { layoutFlood } from './floods.js';
import { layoutRoadProps } from './hazards-layout.js';
import { layoutLandings } from './landings.js';
import { layoutBoats } from './lakes.js';
import { waterAt } from './moats.js';
import { layoutPair } from './pair-layout.js';
import { layoutProps, layoutWayIn, layoutWayOut } from './props-layout.js';
import { groundAt, layoutTerrain } from './terrain.js';
import { layoutZoneTiles } from './tile-layout.js';
import { layoutZoneLights } from './zone-lights.js';
import { layoutWind } from './wind-layout.js';

// weapon crates are off for now so every hero fights with the weapon they start with; the rations
// stay where they are
const WEAPON_CRATES = false;

const FIRST_ZONE = 300;
const ROAD = 300;
// a zone starts once the hero is this far past its left wall
const LEAD_IN = 110;
// the camera keeps the hero this far from the right edge, so the last wave of a zone waits
// until the zone's final screen is in view
const FOLLOW_LEAD = Math.round(VIEW_WIDTH * 0.58);

// a spec's wave is its raiders' kinds, or an ambush of them (ambushes.js), or either at a place
const waveOf = (spec) =>
  Array.isArray(spec) ? { kinds: spec, ambush: null } : { ambush: null, ...spec };

const coverOn = (cover, left) =>
  Array.isArray(cover) ? cover.map((at) => left + at) : left + cover;

// a raider of the wave who stands somewhere from the start: [kind, offset], on the top of whatever is
// there, or [kind, offset, raise], on the first surface no higher than `raise` over the road
const postOn = ([kind, at, raise], left) => ({
  kind,
  x: left + at,
  ...(raise !== undefined && { raise }),
});

// a wave may name its own place, `at` from the zone's left wall, so it fights on the run it was
// drawn for; the others are spread evenly from the zone's start to its last screen. A hiding
// wave's cover is found on the road by its place too
function spreadWaves(waves, { left, from, to }) {
  return waves.map((spec, i) => {
    const wave = waveOf(spec);
    const spread =
      waves.length > 1 ? Math.round(from + ((to - from) * i) / (waves.length - 1)) : from;

    const cover = wave.cover === undefined ? {} : { cover: coverOn(wave.cover, left) };
    const spots = wave.spots ? { spots: wave.spots.map((at) => left + at) } : {};

    return {
      ...wave,
      ...cover,
      ...spots,
      ...(wave.standing && { standing: wave.standing.map((post) => postOn(post, left)) }),
      at: wave.at === undefined ? spread : left + wave.at,
      lock: i === waves.length - 1,
    };
  });
}

// what a zone keeps just as its spec says it
const KEPT = [
  'dust',
  'ambience',
  'raiderBoat',
  'crateAt',
  'posted',
  'throwsDown',
  'gallop',
  'crate',
  'keepsIn',
];

// lists of places in a zone: how far its boss may go (`bossBounds`), and what stands behind the road
// and still stops the Ap's hair (`pillars`, ap-lash.js)
const PLACES = ['bossBounds', 'pillars'];
const placesOf = (spec, left) =>
  Object.fromEntries(
    PLACES.filter((key) => spec[key]).map((key) => [key, spec[key].map((at) => left + at)]),
  );

function zoneExtras(spec, left) {
  return {
    ...pickSet(spec, KEPT),
    ...placesOf(spec, left),
    ...(spec.tiles && { tiles: layoutZoneTiles(spec, { left }) }),
    ...(spec.lights && { lights: layoutZoneLights(spec.lights, left) }),
    ...(spec.wind && { wind: layoutWind(spec.wind, left) }),
    ...(spec.flood && { flood: layoutFlood(spec.flood, left) }),
    ...(spec.turnRaiders && {
      turnRaiders: spec.turnRaiders.map(([kind, at]) => [kind, left + at]),
    }),
    ...(spec.pedestal && { pedestal: { ...spec.pedestal, x: left + spec.pedestal.at } }),
    ...(spec.lookout && { lookout: { ...spec.lookout, x: left + spec.lookout.at } }),
    ...(spec.pair && { pair: layoutPair(spec.pair, left) }),
  };
}

// a boss may sleep on (`bossWakes`, ticks) before he is met
const bossWave = ({ boss, bossWaitsAt, bossWakes }, left) =>
  bossWaitsAt === undefined
    ? [boss]
    : { kinds: [boss], waitsAt: left + bossWaitsAt, ...(bossWakes && { wakes: bossWakes }) };

function layoutZone(spec, { left, label }) {
  const screens = spec.boss ? 1 : spec.screens;
  const right = left + screens * VIEW_WIDTH;
  // a boss waiting on his own ground (`bossWaitsAt`) is met the moment the heroes reach his zone
  const at = left + (spec.bossWaitsAt === undefined ? LEAD_IN : 0);
  const waves = spec.boss ? [bossWave(spec, left)] : spec.waves;
  const lastAt = screens > 1 ? right - FOLLOW_LEAD : at;

  return {
    ...zoneExtras(spec, left),
    at,
    left,
    right,
    screens,
    label: spec.label ?? label,
    boss: spec.boss ?? null,
    lake: Boolean(spec.lake),
    drift: spec.drift ?? false,
    gyro: Boolean(spec.gyro),
    scene: spec.scene ?? null,
    waves: spreadWaves(waves, { left, from: at, to: lastAt }),
  };
}

function layoutZones(spec, number) {
  let left = FIRST_ZONE;
  let fights = 0;

  return spec.zones.map((zoneSpec) => {
    fights += zoneSpec.boss ? 0 : 1;
    const zone = layoutZone(zoneSpec, { left, label: `Zone ${number}-${fights}` });
    left = zone.right + ROAD;

    return zone;
  });
}

// where a crate waits, from its zone's left wall: before the Gallop well back from the jetty Balaha
// rears beside; a zone whose road is not level at the usual spot says its own (`crate`)
const crateSpot = ({ left, gallop, crate = gallop ? -252 : -120 }) => left + crate;

// a crate on the road before every zone a hero walks into and one more inside the wide ones,
// never out on the water
function layoutCrates(zones, items, terrain) {
  const spots = zones.flatMap((zone, index) => {
    const before = reachedByRide(zones, index) ? [] : [crateSpot(zone)];

    return zone.screens > 1 ? [...before, zone.left + (zone.crateAt ?? VIEW_WIDTH + 60)] : before;
  });

  return spots
    .map((x, i) => ({ x, y: groundAt(terrain, x), item: items[i % items.length] }))
    .filter((crate) => WEAPON_CRATES || crate.item === 'ration')
    .filter((crate) => !waterAt(terrain, crate.x));
}

// turns a mission's list of zones into places on the road
export function layoutMission(spec, index) {
  const zones = layoutExits(spec.zones, layoutZones(spec, index + 1));
  const length = lastOf(zones).right;
  const terrain = layoutTerrain(spec.zones, zones, length);
  const props = layoutProps(spec, { length, terrain, zones });

  return {
    ...spec,
    index,
    number: index + 1,
    length,
    zones,
    terrain,
    crates: layoutCrates(zones, spec.crates, terrain),
    ...layoutRoadProps(spec.zones, zones, terrain),
    boats: layoutBoats(spec.zones, zones),
    landings: layoutLandings(spec.zones, zones),
    props,
    wayIn: layoutWayIn(spec, props),
    wayOut: layoutWayOut(lastOf(props)),
  };
}
