import { HEAP_FX } from './heap-colors.js';

export const FX_COLORS = {
  enemyTrail: '#ffe6c8',
  dangerLight: '#ffb09a',
  dustHighlight: '#f6dcb0',
  dustRimDim: '#a8642e',
  shockLight: '#f3e0a8',
  shockDark: '#c9a46a',
  knifeHandle: '#a3302a',
  enemyGhost: '#ffcf9a',
  frenzyGhost: '#d8282e',
  zap: '#7fd8ff',
  slag: '#ff7a1e',
  telegraph: '#ff4a2a',
  // the same in the light tones alone of one who keeps his dark lines, and the edge of light round him
  tellGlow: '#96481c',
  tellRim: '#ffc83a',
  mirage: '#62e6d4',
  mirageDust: '#c9b48a',
  mirageLight: '#d8fff6',
  sunGold: '#ffc83a',
  sunWhite: '#fff4c4',
  // the eyes of a raider hiding behind a cover, catching the light
  coverGlint: '#fff8dc',
  seaSpray: '#d8f4ff',
  seaSpout: ['#f0fcff', '#8fe6ff', '#2a8aa8'],
  // the flood at Phnom Da is silt, never blue: its foam, its thin water and its body
  floodSpout: ['#eeead8', '#b6b5a8', '#8c734c'],
  // the picture of who wades there on the gold water, at his waist and further down
  wadeShade: ['#6f5c3e', '#a5844e'],
  // and the gold sky in the foam round him
  wadeFoam: ['#fff6da', '#dcc08a'],
  deckSplinter: ['#c8925a', '#6e4426'],
  // a dry leaf falling off a hidden raider's leaf cape
  coverLeaf: '#a87838',
  scarabSand: '#e0b45a',
  orbBlue: '#5ab8ff',
  venom: '#8fe03a',
  venomDark: '#3f7a1a',
  venomLight: '#e6ffb0',
  gravel: '#a8703e',
  gravelDark: '#6e4426',
  rock: '#a4562a',
  rockDark: '#5a2a14',
  rockLight: '#d88a4c',
  // the Boulder Thrower's grey stone
  greyStone: '#7e8286',
  greyStoneDark: '#3a3c42',
  greyStoneLight: '#c2c6ca',
  crack: '#2a140a',
  boltShaft: '#8a5a2c',
  boltFletch: '#e0533d',
  potClay: '#c4472e',
  potDark: '#7a2a1c',
  flameDark: '#b8321e',
  stone: '#a8724a',
  stoneDark: '#5e3b26',
  sandstone: '#a9ad94',
  sandstoneDark: '#4f5b49',
  sandstoneGold: '#e2bd62',
  shell: '#2a1a22',
  shellGlint: '#e8c06a',
  // the Prow Bearer's painted bow board: chips of it, and the spark a blade strikes off it
  boardWood: '#b87030',
  boardPaint: '#3aa48e',
  boardSpark: '#f0a444',
  leaf: '#22b94d',
  leafLight: '#9df07a',
  // the light of a blow on a boss who keeps his own colours in it
  blowWhite: '#907888',
  blowGold: '#8e7058',
  // and on a Shade, who is all but black
  shadeWhite: '#b9ab9c',
  shadeGold: '#b08a3c',
  shadeLine: '#1a1420',
  iceBody: '#a8dcff',
  iceShard: '#d8ecff',
  iceDeep: '#5aa8ff',
  spiritFlame: '#9dffe6',
  spiritDeep: '#2f9f8a',
  emberGold: '#ffe066',
  lionGold: '#ffd25a',
  lionDeep: '#b8862a',
  reliefStone: '#c9a97e',
  reliefShade: '#6e5a44',
  reliefRim: '#ffe7a3',
  fissureDark: '#26150c',
  gazeGold: '#ffd84a',
  gazeWhite: '#fff6c8',
  gazeEmber: '#ff9f2a',
  // the Root Guardian's roots glow amber, the stage's own glow, not the Bayon's gold
  amberGold: '#ffb347',
  amberEmber: '#e07b1a',
  gazeDeep: '#c8561c',
  guardianGlow: '#ffcf4a',
  stoneSkin: '#9c9a88',
  stoneSkinDark: '#5d5a4c',
  rootDust: '#8f8a5a',
  lateriteDust: '#a06c46',
  rootCrack: '#1d180c',
  footDust: '#bdb592',
  // the baray's bed and its banks, and the brown stone of the galleries
  baraySand: '#cfac72',
  galleryDust: '#936a47',
  stoneGrit: '#75634e',
  stoneGritLight: '#c2ad84',
  // the sand on the Garuda Court's floor, lit, body and shade
  courtSand: ['#d9b684', '#c39b68', '#ab7f50'],
  // what comes off its stones, lit and in shade
  courtStone: ['#ba8250', '#70482d'],
  // the old city's brick coming down: its dust, its lumps and a dead trunk's splinters (lit, body,
  // shade), and the dry forest's leaves shaken loose by the blow
  brickDust: '#e8c890',
  brickDebris: ['#d0a070', '#96643f', '#4c3a3a'],
  deadwoodDebris: ['#f2e3b6', '#b8a47c', '#706a52'],
  // lit and in shade, off three depths of its bleached wood
  deadwoodSplinters: [
    ['#f2e3b6', '#a0906c'],
    ['#cfbb8e', '#706a52'],
    ['#b8a47c', '#5c5a48'],
  ],
  dryLeaves: ['#c8a050', '#a8783a', '#8a8a48'],
  // the floor a wing is about to sweep: the glow round it, its body, and the heat in its middle
  windWarn: ['#a8402a', '#e2622e', '#ffc850'],
  // what runs out of goods as they break, by their ware (goods-pieces.js)
  wareGrains: {
    ...{ clay: '#a5653f', glaze: '#836b53', krama: '#c9ab80', gourd: '#d2bf96', wood: '#b37f49' },
    ...{ staves: '#b37f49', wicker: '#b88c48', mats: '#cbb070', cloth: '#e9dcb4', rice: '#fff5ce' },
  },
  // paving a fig root heaves before it bursts: the split's lit lip, the slabs, their dust, the warning
  heaveLip: '#e6d2a0',
  heaveSlab: '#b4a274',
  heaveDust: '#d8ccaa',
  heaveWarn: '#c8503a',
  figPulp: '#e08a50',
  foam: '#d6f6ff',
  siltFoam: '#e8e0c6',
  bmFoam: '#fbe9a4',
  // the capping stones of a roof that gives way, light first
  roofDebris: ['#c9965a', '#8a5c34', '#3d2818'],
  ...HEAP_FX,
  jadeFoam: '#e2f8ea',
  jadeLap: '#8fbfb0',
  // the marigold rope seen in the lake
  marigoldSunk: '#b0632a',
  marigoldDeep: '#7a4a30',
  lakeShade: '#10403c',
  // what noon is multiplied by as the False Naga overloads: the warm goes out of it first
  lakeDusk: '#8cb0d8',
  // the False Naga's one light, and the hard sparks a blade strikes off its plates
  falseNagaLight: '#ff6a2a',
  falseNagaSpark: '#ffb27a',
  // the darkest of its water, round a mark that has to hold on cream stone
  falseNagaDeep: '#124a54',
  // the lake over what of it is under water, at its line and down where it is lost
  falseNagaSunk: ['#0c303a50', '#06242cc0'],
  canopyLeaf: '#c2d86a',
  canopyLeafDark: '#6f9a3e',
  // the edge a boat's lamp draws round whoever fights by it in the storm
  lampRim: '#ffc878',
  // the thread of a low sun along the edge of the boss who stands before it
  sunRim: '#ffeab0',
  // a shadow multiplies what it lies on by this, deepening it a little toward a cool dusk
  dropShadow: '#1c1830',
  // the dark edge round a painted storm light, so a bolt still reads against a pale sky
  fxEdge: '#000000',
  rainbow: ['#ff5a6e', '#ffa63a', '#ffe45a', '#6aff8a', '#4ad8ff', '#6a7aff', '#d27aff'],
};
