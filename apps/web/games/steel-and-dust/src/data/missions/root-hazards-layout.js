import { GROUND_Y } from '../../config.js';
import { groundAt } from './terrain.js';

// the underside a block hangs from: the lowest of the zone's blocks over it, or the top of the view
function ceilingOver(spec, offset) {
  const over = (spec.blocks ?? []).filter(([from, to]) => offset >= from && offset < to);

  return over.length ? Math.max(...over.map(([, , , bottom]) => GROUND_Y - bottom)) : 0;
}

// a zone's `fallingBlocks`: [{ at, trigger, stays }] from its left wall, each let go once the
// lead hero passes `trigger`; one that `stays` is left on the floor as a step
export function layoutFallingBlocks(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.fallingBlocks ?? []).map(({ at, trigger, stays = false }) => {
      const x = zones[index].left + at;

      return {
        x,
        trigger: zones[index].left + trigger,
        stays,
        ceiling: ceilingOver(spec, at),
        floor: groundAt(terrain, x),
      };
    }),
  );
}

// a zone's `timberProps`: [{ at }] from its left wall, props one blow knocks out from under the block
// they hold
export function layoutTimberProps(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.timberProps ?? []).map(({ at }) => {
      const x = zones[index].left + at;

      return { x, floor: groundAt(terrain, x) };
    }),
  );
}

// a zone's `rootStrikes`: [{ at, every, first }], roots that burst at `at` from its left wall
// every `every` ticks, the first `first` ticks into its last wave
export function layoutRootStrikes(zoneSpecs, zones) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.rootStrikes ?? []).map(({ at, every, first, glow = null }) => ({
      x: zones[index].left + at,
      glow,
      every,
      first,
      zone: index,
      lastWave: zones[index].waves.length - 1,
    })),
  );
}
