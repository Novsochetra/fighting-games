// the raiders' shores, each a strip of three with the timber painted in: standing, going over, down.
// The terrace's is one squared timber leaning on the pier (sp_zone_terrace_timber.py)
const TERRACE_SHORE = { file: 'topples/sp-terrace-shore', frame: [72, 64], foot: [28, 60] };

// the pier's: a round timber with its bark on, its foot in a square block (sp_zone_fig_shore.py);
// knocked out, it slides off its shelf into the seep and stays there (sp_zone_fig_shore_over.py)
const PIER_SHORE = {
  ...{ file: 'topples/sp-pier-shore', frame: [96, 100], foot: [48, 96] },
  over: {
    file: 'topples/sp-pier-shore-over',
    frame: [112, 132],
    foot: [48, 92],
    frames: 9,
    every: 4,
  },
};

// the ravine tower's two: a forked trunk set nearly upright and a short strut raking in under it
// (sp_zone_ravine_props.py)
const TOWER_FORK = {
  file: 'topples/sp-ravine-fork',
  frame: [132, 134],
  foot: [74, 129],
};
const TOWER_STRUT = {
  file: 'topples/sp-ravine-strut',
  frame: [124, 80],
  foot: [80, 75],
};

// the moat shell's two, standing in the water: bamboos roped together, and beyond them a long trunk
// (sp_zone_moat_shores.py)
const SHELL_BAMBOO = {
  file: 'topples/sp-moat-bamboo',
  frame: [96, 84],
  foot: [54, 78],
};
const SHELL_TIMBER = {
  file: 'topples/sp-moat-timber',
  frame: [152, 134],
  foot: [84, 128],
};

const strip = (name, art) => ({ file: `topples/sp-${name}`, ...art });

const BRICK_FALL = [17, 22, 28, 35, 43, 52, 62, 73, 84];

// what the hero fells, by its `look`: one strip of frames each, made by concepts/stages/
// sambor-prei-kuk/scripts/sp_topples.py, standing, leaning, two giving way, then one for each angle of
// `fall` (degrees from upright). `foot` is the pixel of every frame on the edge it falls from, at its
// walk line, and `lean` the angle it stands at once it leans, where its fall starts. One that leaves no
// bridge breaks up into its `rubble`; one that may fall left has a strip, a shore and rubble for that
// (`left`, `leftShore`, `leftRubble`), turned round as they are drawn and painted so that the sun stays
// on the same side
export const SAMBOR_PREI_KUK_TOPPLES = {
  tree: strip('tree', {
    frame: [212, 190],
    foot: [46, 154],
    lean: 13,
    fall: [20, 26, 32, 39, 47, 56, 66, 77, 87],
  }),
  shell: strip('shell', {
    frame: [214, 198],
    foot: [54, 152],
    lean: 11,
    fall: BRICK_FALL,
    shore: SHELL_BAMBOO,
    shores: [SHELL_BAMBOO, SHELL_TIMBER],
  }),
  tower: strip('tower', {
    frame: [220, 198],
    foot: [60, 152],
    lean: 11,
    fall: BRICK_FALL,
    shore: TOWER_FORK,
    shores: [TOWER_FORK, TOWER_STRUT],
  }),
  pier: strip('pier', {
    frame: [238, 212],
    foot: [56, 166],
    lean: 11,
    fall: BRICK_FALL,
    shore: PIER_SHORE,
  }),
  terracePier: strip('terrace-pier', {
    frame: [112, 96],
    foot: [34, 84],
    lean: 10,
    fall: [16, 23, 31, 40, 50, 61, 73, 86],
    shore: TERRACE_SHORE,
    left: 'topples/sp-terrace-pier-left',
    leftShore: 'topples/sp-terrace-shore-left',
    rubble: { file: 'topples/sp-terrace-rubble', frame: [128, 68], foot: [36, 43] },
    leftRubble: 'topples/sp-terrace-rubble-left',
  }),
};

// each fallen one as the deck it becomes (`deck` in a zone's `topples`); `walk` is its walk line's row
export const SAMBOR_PREI_KUK_TOPPLE_DECKS = {
  spTreeBridge: { file: 'decks/sp-tree-bridge', walk: 16 },
  spShellBridge: { file: 'decks/sp-shell-bridge', walk: 17 },
  spTowerBridge: { file: 'decks/sp-tower-bridge', walk: 17 },
  spPierBridge: { file: 'decks/sp-pier-bridge', walk: 17 },
};
