import { itemsOf, pathsOf } from '../../../../../packages/map/src/map-layers.js';
import { upgradeMap } from '../../../../../packages/map/src/upgrade-map.js';
import { VIEW_WIDTH } from '../../config.js';

export const ROAD_PROP_KEYS = {
  keg: 'kegs',
  tree: 'trees',
  campfire: 'campfires',
  hammer: 'hammers',
  'spike-trap': 'spikeTraps',
  boulder: 'boulders',
  quicksand: 'quicksand',
  vent: 'vents',
  slab: 'slabs',
  tower: 'towers',
  nest: 'nests',
};

const waveOf = ({ kinds, ambush }) => ({ kinds, ambush: ambush ?? null });

function zoneOf({ x, width, props }) {
  const zone = { left: x, ...(props.label && { label: props.label }) };

  return props.boss
    ? { ...zone, boss: props.boss }
    : { ...zone, screens: width / VIEW_WIDTH, waves: props.waves.map(waveOf) };
}

// the missions' specs gave what stood on the road before a zone to that zone, at an offset below 0,
// so each road comes out of its map laid out as it was
function zoneIndexAt(zones, x) {
  const index = zones.findIndex((zone) => x < zone.left + zone.width);

  return index === -1 ? zones.length - 1 : index;
}

function placedOf(item) {
  if (item.kind === 'platform') {
    const { width, rise, material } = item.props;

    return ['platforms', (at) => ({ at, width, rise, kind: material })];
  }

  if (item.kind === 'conveyor') {
    const { segments, direction } = item.props;

    return ['conveyors', (at) => ({ at, segments, direction })];
  }

  return [ROAD_PROP_KEYS[item.kind], (at) => at];
}

function place(zoneSpecs, bounds, { key, x, valueAt }) {
  const index = zoneIndexAt(bounds, x);
  const zone = zoneSpecs[index];

  zone[key] = [...(zone[key] ?? []), valueAt(x - bounds[index].left)];
}

function placeAll(map, zoneSpecs, bounds) {
  for (const item of itemsOf(map, 'props')) {
    const [key, valueAt] = placedOf(item);
    place(zoneSpecs, bounds, { key, x: item.x, valueAt });
  }

  for (const moat of itemsOf(map, 'water')) {
    const valueAt = (from) => [from, from + moat.width];
    place(zoneSpecs, bounds, { key: 'moats', x: moat.x, valueAt });
  }
}

export function specOfMap(source) {
  const map = upgradeMap(source);

  const regions = itemsOf(map, 'zones');
  const bounds = regions.map(({ x, width }) => ({ left: x, width }));
  const zones = regions.map(zoneOf);
  placeAll(map, zones, bounds);

  return {
    name: map.name,
    ...map.properties,
    zones,
    paths: pathsOf(map, 'ground'),
  };
}
