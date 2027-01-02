// every ground of the mission is a strip kit from the tile maker, under its set's own name
const kitOf = (name, tone) => ({
  name,
  autotile: true,
  strip: true,
  fringe: true,
  mat: true,
  corners: true,
  depthShade: 1,
  depthMax: 0.3,
  shade: tone,
  backTone: `${tone}Back`,
  backShade: 0.42,
  hollow: 4,
});

export const PHNOM_KULEN_KITS = [
  // warm grey sandstone on umber earth
  kitOf('pk2-trail', 'pk2Trail'),
  // the river's sand-coloured stone over its dark bed
  kitOf('pk2-river', 'pk2River'),
  // the cave's blue-grey slate, wet and dark
  kitOf('pk2-cave', 'pk2Cave'),
  // the cliff's pale ochre beside the falls
  kitOf('pk2-falls', 'pk2Falls'),
  // the terraces' mossy grey stone with red laterite in it
  kitOf('pk2-elephant', 'pk2Elephant'),
  // the crown's grey-green stone, with the ship's own plates and cables in it
  kitOf('pk2-crown', 'pk2Crown'),
];

// what stands on the ground of each zone
const DRESS = {
  trail: [
    ...['fern', 'fern-small', 'fern-small-turned', 'fern-low', 'mushrooms', 'bush', 'bush-turned'],
    ...['marker', 'basket-empty', 'jar', 'creeper', 'creeper-long'],
  ],
  river: [
    ...['reeds', 'reeds-turned', 'reeds-low', 'fern-stone-turned', 'boulder-small'],
    ...['shard', 'fish-trap', 'net'],
  ],
  cave: [
    ...['drip-1', 'drip-2', 'drip-2-turned', 'drip-3', 'drip-3-turned', 'drip-4', 'drip-5'],
    ...['roots', 'roots-long', 'pale-fern', 'pale-fern-low', 'pale-fern-tall', 'shelf-mushrooms'],
    ...['spire-3', 'rubble', 'lamp', 'rope', 'seam', 'frame', 'frame-turned'],
  ],
  falls: [
    ...['hanging-bush', 'hanging-bush-small', 'crates', 'lantern-post', 'awning', 'sacks'],
    ...['barrels', 'reel', 'winch'],
  ],
  elephant: [
    ...['root-wall', 'fern', 'fern-low', 'lion', 'lion-turned', 'basin', 'roof-tiles'],
    ...['bush', 'grass', 'stone-frog'],
  ],
  crown: ['lamp', 'lamp-dark', 'cable-stones'],
};

// set by the left end of its picture, as the designs are written
const dressOf = ([art, names]) => names.map((name) => [`pk2-${art}-${name}`, { anchor: 'left' }]);

export const PHNOM_KULEN_DRESS = Object.fromEntries(Object.entries(DRESS).flatMap(dressOf));
