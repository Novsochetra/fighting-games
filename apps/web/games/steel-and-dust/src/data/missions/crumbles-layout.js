import { GROUND_Y } from '../../config.js';

// a zone's `crumble`: { platform, block, below, warn }, the zone's platform and block (by their
// place in its lists) that give way once its boss is down to `below` of its health, after `warn`
// ticks of warning
export function layoutCrumbles(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) => {
    const crumble = spec.crumble;
    const deck = crumble && spec.platforms?.[crumble.platform];
    if (!deck) {
      return [];
    }

    const x = zones[index].left + deck.at;
    const platform = terrain.platforms.find((each) => each.x === x && each.width === deck.width);

    const [from, to, topRise] = spec.blocks?.[crumble.block] ?? [];
    const block =
      from === undefined
        ? null
        : { from: zones[index].left + from, to: zones[index].left + to, top: GROUND_Y - topRise };

    const { below, warn } = crumble;

    return [{ zone: index, platform: { x, y: platform.y, width: deck.width }, block, below, warn }];
  });
}
