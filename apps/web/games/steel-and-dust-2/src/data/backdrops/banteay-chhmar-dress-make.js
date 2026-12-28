// how a table of this mission's dressing is written: `names` is a list of pieces set apart by
// spaces, each drawn from `dress/<name>`; one that moves has its frames at `dress/<name>-0` and on
export const still = (names, options = {}) =>
  Object.fromEntries(
    names
      .trim()
      .split(/\s+/)
      .map((name) => [name, { ...options }]),
  );

export function playing(names, count, period, options = {}) {
  const tables = names
    .trim()
    .split(/\s+/)
    .map((name) => {
      const frames = Array.from({ length: count }, (_, i) => `dress/${name}-${i}`);

      return [name, { file: frames[0], frames, period, ...options }];
    });

  return Object.fromEntries(tables);
}
