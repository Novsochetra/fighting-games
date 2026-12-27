const frames = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

// the pictures of Krut's storm, out of ChatGPT's two painted ones (`pk_court_painted_storm_bank.py`, `_storm_burst.py`)
export const STORM_FX = [
  ...['storm-right', 'storm-left'].flatMap((name) => [name, `${name}-blown`]),
  ...['storm-lean', 'storm-lean-torn'],
  ...['storm-burst', 'storm-burst-b'].flatMap((name) => frames(name, 6)),
  // the last of them is the first of him, still faint
  ...frames('krut-shade', 5),
  // the gold of his head in each of his poses
  ...frames('krut-glint', 4).flatMap((name) => frames(name, 2)),
  // what its gale drives along the floor, for each way it goes (`pk_court_painted_gust.py`)
  ...['bank', 'tail', 'low'].flatMap((name) =>
    ['storm', 'storm-turned'].flatMap((way) => frames(`gust-${name}-${way}`, 8)),
  ),
];
