// each kit eases into its own jade shade (`shade`, named in the theme's `kitShades`) from a block and
// a half under its walk line, and never past `depthMax`, so deep ground still reads as its own stone;
// its back walls are laid over with a paler tone of it (`backTone`, as much as `backShade`), so dark
// raiders stand out against them
const stripKit = (name, shade, { depthMax, backShade }) => ({
  name: `np-${name}`,
  autotile: true,
  strip: true,
  fringe: true,
  tops: true,
  depthShade: 1,
  depthMax,
  shade,
  backTone: `${shade}Back`,
  backShade,
});

export const NEAK_PEAN_KITS = [
  // the first zone's dyke wears its whole face as pictures laid over these tiles (`ed-dyke-a` and on)
  { ...stripKit('dyke', 'npEdge', { depthMax: 0, backShade: 0.45 }), fringe: false },
  stripKit('causeway', 'npCauseway', { depthMax: 0.3, backShade: 0.45 }),
  stripKit('pools', 'npPools', { depthMax: 0.32, backShade: 0.42 }),
  // the Conduit's floors and vault are one painting over its tiles (cz-stone in neak-pean-dress-conduit.js)
  { ...stripKit('drain', 'npDrain', { depthMax: 0.5, backShade: 0.4 }), fringe: false },
  // the island's stone is painted whole over its tiles (neak-pean-dress-island.js): nothing hangs there
  { ...stripKit('isle', 'npIsle', { depthMax: 0.24, backShade: 0.4 }), fringe: false },
];

// the walls painted for the back of hollows and halls, named by a zone's `backs`
export const NEAK_PEAN_BACK_TEXTURES = ['np-drain-back'];
