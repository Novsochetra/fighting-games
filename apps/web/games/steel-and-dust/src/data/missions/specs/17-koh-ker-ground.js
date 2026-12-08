// a ground written as `offset rise` pairs, a corner each, read into the spec's [offset, rise] list
export const groundOf = (text) => {
  const numbers = text.trim().split(/\s+/).map(Number);

  return numbers.flatMap((value, i) => (i % 2 ? [] : [[value, numbers[i + 1]]]));
};

// the nose piece on every riser of a ground (`<kit>-nose-l` where it steps up going right,
// `-r` where it steps down), its top on the upper tread's walk line and its outer pixels past the
// riser's face; a stretch built of its own stair piece (`skip`, [from, to]) has its own nosing
const NOSE = 12;

function nosesOf(ground, kit, skip) {
  const skipped = (x) => skip.some(([from, to]) => x >= from && x <= to);

  return ground.slice(1).flatMap(([x, rise], i) => {
    const [before, was] = ground[i];
    if (before !== x || was === rise || skipped(x)) {
      return [];
    }

    return rise > was ? [[x + 2, `${kit}-nose-l`, -NOSE]] : [[x - 2, `${kit}-nose-r`, -NOSE]];
  });
}

export const withNoses = (spec, kit, skip = []) => ({
  ...spec,
  dress: [...spec.dress, ...nosesOf(spec.ground, kit, skip)],
});
