import { VIEW_WIDTH } from '../../config.js';
import { lastOf } from '../../lib/lists.js';
import { layoutExits, reachedByRide } from './exits.js';
import { layoutRoadProps } from './hazards-layout.js';
import { layoutLandings } from './landings.js';
import { layoutBoats } from './lakes.js';
import { waterAt } from './moats.js';
import { layoutProps, layoutWayIn, layoutWayOut } from './props-layout.js';
import { slotOf } from './slots.js';
import { groundAt, layoutTerrain } from './terrain.js';
import { bossWave, spreadWaves } from './waves-layout.js';
import { zoneExtras } from './zone-extras.js';

// weapon crates are off for now so every hero fights with the weapon they start with; the rations
// stay where they are
const WEAPON_CRATES = false;

const FIRST_ZONE = 300;
// the road a zone is walked into over, unless it says its own (`road`)
const ROAD = 300;
// a zone starts once the hero is this far past its left wall
const LEAD_IN = 110;
// the camera keeps the hero this far from the right edge, so the last wave of a zone waits
// until the zone's final screen is in view
const FOLLOW_LEAD = Math.round(VIEW_WIDTH * 0.58);

// a boss has his zone to himself, or comes after the last of its own waves, once all of them are down
function wavesOf(spec, left) {
  if (!spec.boss) {
    return spec.waves;
  }

  return [...(spec.waves ?? []), { ...bossWave(spec, left), ...(spec.waves && { alone: true }) }];
}

function layoutZone(spec, { left, label }) {
  const screens = spec.boss && !spec.waves ? 1 : spec.screens;
  const right = left + screens * VIEW_WIDTH;
  // a boss waiting on his own ground (`bossWaitsAt`) is met the moment the heroes reach his zone
  const at = left + (spec.bossWaitsAt === undefined ? LEAD_IN : 0);
  const waves = wavesOf(spec, left);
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

  return spec.zones.map((zoneSpec, i) => {
    fights += zoneSpec.boss ? 0 : 1;
    left += i > 0 ? (zoneSpec.road ?? ROAD) : 0;
    const zone = layoutZone(zoneSpec, { left, label: `Zone ${number}-${fights}` });
    left = zone.right;

    return zone;
  });
}

// where a crate waits, from its zone's left wall: before the Gallop well back from the jetty Balaha
// rears beside; a zone whose road is not level at the usual spot says its own (`crate`)
const crateSpot = ({ left, gallop, crate = gallop ? -252 : -120 }) => left + crate;

// a crate on the road before every zone a hero walks into (`crateLow`: in a low bowl, where a crate would
// hide what is painted behind it) and one more inside the wide ones, never out on the water; `crateKind` is the
// kind of breakable they are where they are not the road's own crate
function layoutCrates(zones, items, terrain) {
  const spots = zones.flatMap((zone, index) => {
    const { crateKind: kind } = zone;
    const before = reachedByRide(zones, index)
      ? []
      : [{ x: crateSpot(zone), low: zone.crateLow, kind }];

    return zone.screens > 1
      ? [...before, { x: zone.left + (zone.crateAt ?? VIEW_WIDTH + 60), kind }]
      : before;
  });

  return spots
    .map(({ x, low, kind }, i) => ({
      ...{ x, y: groundAt(terrain, x), item: items[i % items.length] },
      ...(low && { low }),
      ...(kind && { kind }),
    }))
    .filter((crate) => WEAPON_CRATES || crate.item === 'ration')
    .filter((crate) => !waterAt(terrain, crate.x));
}

// a last zone may have road past it (`roadPast`), where the door stands behind a boss's one screen
const lengthOf = (zoneSpecs, zones) => lastOf(zones).right + (lastOf(zoneSpecs).roadPast ?? 0);

// turns a mission's list of zones into places on the road
export function layoutMission(spec, index) {
  const zones = layoutExits(spec.zones, layoutZones(spec, index + 1));
  const length = lengthOf(spec.zones, zones);
  const terrain = layoutTerrain(spec.zones, zones, length);
  const props = layoutProps(spec, { length, terrain, zones });

  return {
    ...spec,
    index,
    slot: slotOf(index),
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
