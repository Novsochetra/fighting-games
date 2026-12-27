import { BREAKABLE_KINDS } from './lake-hazards.js';

// the frames a breakable is drawn as, whole and broken: the one it was laid with (`look`), or the next of those its
// kind takes in turn along the road (`wholes` of its sheet, lake-prop-sets.js)
export function breakableLook(thing, place, wholes) {
  const { frame } = BREAKABLE_KINDS[thing.kind];
  const looks = thing.look === undefined ? (wholes?.[thing.kind] ?? [frame]) : [thing.look];
  const [whole, broken = frame + 1] = [looks[place % looks.length]].flat();

  return { whole, broken };
}
