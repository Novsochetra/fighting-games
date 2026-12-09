import { MAP_VERSION } from './map-format.js';

const FORMAT_UPGRADES = {};

export function upgradeMap(map, { steps = FORMAT_UPGRADES, to = MAP_VERSION } = {}) {
  if (map.version > to) {
    throw new Error(`The map ${map.name} is version ${map.version}, newer than ${to}.`);
  }

  let upgraded = map;
  while (upgraded.version < to) {
    const step = steps[upgraded.version];
    if (!step) {
      throw new Error(`No way to bring a version ${upgraded.version} map up to ${to}.`);
    }

    upgraded = { ...step(upgraded), version: upgraded.version + 1 };
  }

  return upgraded;
}
