import { GROUND_Y } from '../../config.js';
import { groundAt } from './terrain.js';

// the underside a block hangs from: the lowest of the zone's blocks over it, or the top of the view
function ceilingOver(spec, offset) {
  const over = (spec.blocks ?? []).filter(([from, to]) => offset >= from && offset < to);

  return over.length ? Math.max(...over.map(([, , , bottom]) => GROUND_Y - bottom)) : 0;
}

// a zone's `fallingBlocks`: [{ at, trigger, stays, stone, crumbs }] from its left wall, each let go once
// the lead hero passes `trigger`, or with none only when a Rope Hauler pulls it down; one that `stays`
// is left on the floor as a step, one may have a picture of its own (`stone`), and one with `crumbs`
// comes down in bricks and rolling dust
export function layoutFallingBlocks(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.fallingBlocks ?? []).map(({ at, trigger = Infinity, stays = false, stone, crumbs }) => {
      const x = zones[index].left + at;

      return {
        x,
        trigger: zones[index].left + trigger,
        stays,
        ...(stone && { stone }),
        ceiling: ceilingOver(spec, at),
        floor: groundAt(terrain, x),
        ...(crumbs && { crumbs }),
      };
    }),
  );
}

// a zone's `timberProps`: [{ at, stays, size, look, crumbs }] from its left wall, props one blow knocks
// out from under the block they hold; a block that `stays` is left there as a step, `size` ([width,
// height]) big if it is not a falling block's own; `look` ends the names of the pictures of one with a
// face of its own
export function layoutTimberProps(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.timberProps ?? []).map(({ at, ...block }) => {
      const x = zones[index].left + at;

      return { x, floor: groundAt(terrain, x), ...block };
    }),
  );
}

// a zone's `rootStrikes`: [{ at, every, first, glow, wave, turned, sprite }], roots that burst at
// `at` from its left wall every `every` ticks, the first `first` ticks into its last wave, or into the
// wave it names (`wave`, the first being 0); `turned` ones wait for the zone's boss to turn (his phase
// two), and a road's own root is drawn from its own strip (`sprite`)
export function layoutRootStrikes(zoneSpecs, zones) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.rootStrikes ?? []).map(({ at, every, first, glow = null, wave, turned, sprite }) => ({
      x: zones[index].left + at,
      glow,
      every,
      first,
      zone: index,
      lastWave: zones[index].waves.length - 1,
      ...(wave !== undefined && { wave }),
      ...(turned && { turned }),
      ...(sprite && { sprite }),
    })),
  );
}
