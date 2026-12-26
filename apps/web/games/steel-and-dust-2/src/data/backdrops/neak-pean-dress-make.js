// how a table of this mission's dressing is written: `names` is a list of pieces set apart by
// spaces, each drawn from `dress/<name>`; one that moves has its frames at `dress/<name>-0` and on
export const still = (names, options = {}) =>
  Object.fromEntries(
    names
      .trim()
      .split(/\s+/)
      .map((name) => [name, { ...options }]),
  );

export function inOrder(name, order, period, options = {}) {
  const frames = order.map((frame) => `dress/${name}-${frame}`);

  return { file: frames[0], frames, period, ...options };
}

export function playing(names, count, period, options = {}) {
  const order = Array.from({ length: count }, (_, i) => i);
  const tables = names
    .trim()
    .split(/\s+/)
    .map((name) => [name, inOrder(name, order, period, options)]);

  return Object.fromEntries(tables);
}
