import { FLOOD_LOOKS } from '../../../art/flood-colors.js';
import { findLast } from '../../../lib/lists.js';
import { clamp } from '../../../lib/math.js';

// where the road is walked on, a water turns into the next one's across this much of it, half on
// either side of the line between the two. It lies on the road and not on the screen: a camera that
// catches up with a hero turns no water under his eyes. So wide a step is too near the last in
// colour to be made out
const GRADE = { width: 320, step: 20 };
const HALF = GRADE.width / 2;
const STEPS = Array.from({ length: GRADE.width / GRADE.step + 1 }, (_, i) => i * GRADE.step - HALF);

const pastLine = (x, line) => clamp((x - line) / GRADE.width + 0.5, 0, 1);

function coatOf(floods, flood) {
  const meets = (side) => floods.some(({ zone }) => zone === flood.zone + side);
  const comes = flood.joined.before && meets(-1) ? flood.from : -Infinity;
  const goes = flood.joined.after && meets(1) ? flood.to : Infinity;

  return {
    from: comes === flood.from ? comes - HALF : flood.from,
    to: goes === flood.to ? goes + HALF : flood.to,
    comes,
    goes,
  };
}

// the runs a coat covers, cut where a line's steps lie: `share`, how much of what is under it the
// piece hides, and `left`, how much of it the next coat has left to be seen
function piecesOf(runs, { from, to, comes, goes }, lines) {
  const steps = lines.filter(Number.isFinite).flatMap((line) => STEPS.map((step) => line + step));

  return runs.flatMap((run) => {
    const start = Math.max(run.from, from);
    const end = Math.min(run.to, to);
    const cuts = steps.filter((x) => x > start && x < end);
    const ends = end > start ? [...cuts, end] : [];

    return ends.map((right, i) => {
      const left = i ? cuts[i - 1] : start;
      const middle = (left + right) / 2;
      const shares = { share: pastLine(middle, comes), left: 1 - pastLine(middle, goes) };

      return { ...run, from: left, to: right, ...shares };
    });
  });
}

// the coats of colour the water in view wears from left to right, each over the one before it: its
// picture, the pieces it lies on, and those of what is its `own` alone and goes as it does
export function coatsOn(art, floods, runs) {
  return floods.flatMap((flood) => {
    const picture = art.looks[flood.look];
    const coat = coatOf(floods, flood);
    const pieces = picture?.ready ? piecesOf(runs, coat, [coat.comes]) : [];
    const own = pieces.length ? piecesOf(runs, coat, [coat.comes, coat.goes]) : [];

    return pieces.length
      ? [{ image: picture.image, deep: FLOOD_LOOKS[flood.look].deep, pieces, own }]
      : [];
  });
}

// what is stamped on the water at x is the picture it wears most of there, and it mirrors as much
// as its colours do there; null until that picture has come
export function lookAt(art, floods, x) {
  const worn = floods
    .map((flood) => ({ flood, ...coatOf(floods, flood) }))
    .filter(({ from, to }) => x >= from && x < to)
    .map(({ flood, comes }) => ({ look: flood.look, share: pastLine(x, comes) }));
  const most = findLast(worn, ({ share }) => share > 0.5) ?? worn[0];
  const picture = art.looks[most?.look];
  const mirror = worn.reduce(
    (sum, { look, share }) => sum + (FLOOD_LOOKS[look].mirror - sum) * share,
    0,
  );

  return picture?.ready ? { image: picture.image, mirror } : null;
}
