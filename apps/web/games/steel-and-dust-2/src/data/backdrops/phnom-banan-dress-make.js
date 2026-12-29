// how a table of this mission's dressing is written: `names` is a list of pieces set apart by
// spaces, each drawn from `dress/<name>`; one that moves has its frames at `dress/<name>-0` and on
const namesOf = (names) => names.trim().split(/\s+/);

export const still = (names, options = {}) =>
  Object.fromEntries(namesOf(names).map((name) => [name, { ...options }]));

// an animal that keeps to a pose for a while and only then stirs: `beats` are numbers of the
// pictures `dress/<pictures>-<n>`
export function holding(name, beats, { pictures = name, ...options }) {
  const frames = beats.map((pose) => `dress/${pictures}-${pose}`);

  return { [name]: { file: frames[0], frames, ...options } };
}

export function playing(names, count, period, options = {}) {
  const tables = namesOf(names).map((name) => {
    const frames = Array.from({ length: count }, (_, i) => `dress/${name}-${i}`);

    return [name, { file: frames[0], frames, period, ...options }];
  });

  return Object.fromEntries(tables);
}
