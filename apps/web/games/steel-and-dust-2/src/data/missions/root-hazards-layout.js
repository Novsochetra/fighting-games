import { GROUND_Y } from '../../config.js';
import { FALLING_BLOCK } from '../falling-blocks.js';
import { groundAt } from './terrain.js';

// the underside a block hangs from: the lowest of the zone's blocks over it, or the top of the view
function ceilingOver(spec, offset) {
  const over = (spec.blocks ?? []).filter(([from, to]) => offset >= from && offset < to);

  return over.length ? Math.max(...over.map(([, , , bottom]) => GROUND_Y - bottom)) : 0;
}

// a load that hangs on a rope of its own has its foot this high over the road's line, whatever is over it
const ceilingFor = (spec, { at, foot, stays }) =>
  foot === undefined ? ceilingOver(spec, at) : GROUND_Y - foot - (stays ? FALLING_BLOCK.held : 0);

// a zone's `fallingBlocks`: [{ at, trigger, stays, stone, crumbs, foot, size, warn, dust }] from its left
// wall, each let go once the lead hero passes `trigger`, or with none only when a Rope Hauler pulls it down;
// one that `stays` is left on the floor as a step, `size` ([width, height]) big if it is not a falling
// block's own, one may have a picture of its own (`stone`), and one with `crumbs` comes down in bricks and
// rolling dust; `foot` is how high its underside hangs over the road's line where that is not under the block
// over it (a crane's load in the open), and `hang` how far under it the foot of a dripstone hangs; `warn` is
// how many ticks one gives of its own, with grit, a crack and a shadow that darkens; `dust` names the dust it
// lands in where the road's stones are of another colour than a root's earth
export function layoutFallingBlocks(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.fallingBlocks ?? []).map(
      ({ at, trigger = Infinity, stays = false, foot, hang, ...own }) => {
        const x = zones[index].left + at;
        const { stone, crumbs, size, warn, dust } = own;

        return {
          x,
          trigger: zones[index].left + trigger,
          stays,
          ...(stone && { stone }),
          ceiling: ceilingFor(spec, { at, foot, stays }),
          ...(hang && { hang }),
          floor: groundAt(terrain, x),
          ...(crumbs && { crumbs }),
          ...(size && { size }),
          ...(warn && { warn }),
          ...(dust && { dust }),
        };
      },
    ),
  );
}

// a zone's `timberProps`: [{ at, stays, size, look, crumbs }] from its left wall, props one blow knocks
// out from under the block they hold; a block that `stays` is left there as a step, `size` ([width,
// height]) big if it is not a falling block's own; `look` ends the names of the pictures of one with a
// face of its own. One that is a crane ({ drop, rise }) holds its block out beside its post and lets it
// fall `drop` to the right of it (left below nothing), onto the floor there, from its underside's `rise`
// over the post's foot
export function layoutTimberProps(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.timberProps ?? []).map(({ at, ...block }) => {
      const x = zones[index].left + at;

      return {
        ...{ x, floor: groundAt(terrain, x), ...block },
        ...(block.drop && { dropFloor: groundAt(terrain, x + block.drop) }),
      };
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
