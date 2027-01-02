import { HIGH, LOW } from './design-walker.js';

// how a hero gets about each zone of Phnom Kulen, in the columns and rows of its design.
// `ways`: [what, from, to, the row he starts on (null: the ground), how far up he looks for a floor, the
// highest and the lowest row his feet are on]; `climbs`: [what, where he stands, from and toward for his
// jump (straight up where the two are one), the row he comes down on]
const TRAIL = {
  label: 'the Lychee Trail',
  place: { scene: 'trail', left: -300 },
  ways: [
    ['the whole trail, by its high ways', 60, 1800, null, HIGH, [94, 176]],
    ['the whole trail back, by its high ways', 1800, 40, null, HIGH, [94, 184]],
    ['the whole trail, by its low ways', 60, 1800, null, LOW, [96, 176]],
    ['the whole trail back, by its low ways', 1800, 40, null, LOW, [100, 184]],
    ["the hanging rock's back", 300, 520, 56, LOW, [49, 62]],
    ["the hanging rock's back, to the left", 520, 275, 66, LOW, [49, 68]],
    ['the camp under the hanging rock', 290, 540, 170, LOW, [170, 176]],
    ['the root bridge', 640, 920, 136, LOW, [134, 142]],
    ['the root bridge, to the left', 920, 640, 136, LOW, [134, 142]],
    ['the gully under the bridge', 710, 920, 192, LOW, [136, 192]],
    ['the sunken way under the old rock', 1030, 1220, 184, LOW, [184, 184]],
    ['the roof over the sunken way', 940, 1180, 94, HIGH, [94, 104]],
    ['the fallen trunk', 1240, 1420, 107, LOW, [107, 125]],
    ['the dip under the fallen trunk', 1330, 1420, 184, LOW, [184, 184]],
    ["the pickers' platform", 1460, 1550, 121, LOW, [121, 121]],
  ],
  climbs: [
    ['off the terrace onto the low bough', [170, 144], [170, 212], 92],
    ['off the bough onto the hanging rock', [240, 88], [250, 290], 52],
    ['onto the boulder', [925, 136], [925, 950], 94],
    ['off the boulder onto the old rock', [980, 94], [992, 1070], 96],
    ['out of the gully to the left', [720, 192], [712, 695], 152],
    ['out of the sunken way to the left', [1040, 184], [1036, 1010], 136],
    ['onto the second boulder', [1215, 152], [1216, 1250], 107],
    ['out of the dip to the left', [1350, 184], [1345, 1320], 152],
    ["off the pickers' platform onto the second tree's bough", [1530, 121], [1540, 1600], 96],
    ["off the last terrace onto the second tree's bough", [1690, 136], [1690, 1640], 100],
  ],
};

const RIVER = {
  label: 'the Carved River',
  place: { scene: 'river', left: -296 },
  ways: [
    ['the whole river, by its high ways', 20, 1140, null, HIGH, [80, 200]],
    ['the whole river back, by its high ways', 1140, 20, null, HIGH, [120, 184]],
    ['the whole river, by its low ways', 20, 1140, null, LOW, [80, 200]],
    ["the carved lotus's back", 228, 300, 164, LOW, [161, 164]],
    ['the back of the stone bridge', 488, 694, 86, LOW, [80, 86]],
    ['the back of the stone bridge, to the left', 694, 488, 92, LOW, [80, 92]],
    ['the pool under the stone bridge', 490, 760, 184, LOW, [152, 184]],
    ['the log over the last pool', 886, 988, 127, LOW, [127, 131]],
    ['the log, to the left', 988, 886, 128, LOW, [127, 131]],
    ['the pool under the log', 890, 1100, 184, LOW, [168, 184]],
    ['the low way through the rock', 1000, 1118, 168, LOW, [168, 168]],
  ],
  climbs: [
    ['off the terrace onto the stone bridge', [460, 120], [462, 520], 80],
    ["out of the pool up the bridge's near leg", [530, 184], [528, 498], 134],
    ['straight up from that ledge onto its back', [508, 134], [498, 498], 86],
    ['off the ledge back onto the terrace', [484, 104], [482, 440], 120],
    ['out of the last pool onto the log', [940, 184], [940, 950], 128],
    ['off the log onto the rock', [984, 128], [986, 1034], 96],
    ['out of the carved bed to the left', [176, 200], [172, 140], 160],
  ],
};

const CAVE = {
  label: 'the cave Behind the Falls',
  place: { scene: 'cave', left: -296 },
  ways: [
    ['the whole cave', 10, 1140, null, HIGH, [136, 192]],
    ['the whole cave back', 1140, 10, null, LOW, [134, 176]],
    ['the floor through the foot of the stone tower', 140, 400, 192, LOW, [192, 192]],
    ["the tower's broad ledge", 160, 400, 134, LOW, [134, 134]],
    ["the tower's upper floor", 175, 390, 76, LOW, [72, 85]],
    ["the tower's upper floor, to the left", 390, 175, 85, LOW, [76, 85]],
    ['the plank bridge', 490, 690, 144, LOW, [144, 146]],
    ['the pool under the plank bridge', 520, 700, 200, LOW, [160, 200]],
    ["the tunnel's roof, to the left", 1000, 838, 90, LOW, [80, 90]],
    ['the low tunnel', 840, 1000, 160, LOW, [160, 160]],
  ],
  climbs: [
    ["onto the tower's broad ledge", [120, 176], [122, 170], 134],
    ["onto the tower's broad ledge from the right", [430, 176], [428, 400], 134],
    ["straight up onto the tower's upper floor", [340, 134], [340, 340], 85],
    ["over the fallen stone to the upper floor's left end", [310, 85], [310, 292], 76],
    ["off the last step onto the tunnel's roof", [820, 136], [818, 850], 88],
    ['out of the pool to the left', [520, 200], [518, 500], 160],
    ['out of the pool to the right', [640, 184], [642, 690], 160],
  ],
};

const FALLS = {
  label: 'the Great Falls',
  place: { scene: 'falls', left: -296 },
  ways: [
    ['the whole zone, over the stage', 10, 1140, null, HIGH, [58, 168]],
    ['the whole zone back', 1140, 10, null, LOW, [102, 168]],
    ['the long ledge', 210, 368, 150, LOW, [150, 150]],
    ['the low way under the long ledge', 210, 380, 192, LOW, [192, 192]],
    ['the top of the cliff', 742, 908, 88, LOW, [88, 96]],
    ['the low way under the cliff', 770, 1100, 168, LOW, [168, 168]],
    ['the low way under the cliff, to the left', 1100, 720, 168, LOW, [168, 168]],
  ],
  climbs: [
    ['straight up from the low way onto the long ledge', [300, 192], [300, 300], 150],
    ["onto the stage's low boards", [600, 184], [600, 600], 144],
    ["onto the stage's middle boards", [600, 144], [600, 600], 102],
    ["onto the stage's high boards", [600, 102], [600, 600], 58],
    ['from the high boards over to the cliff', [698, 58], [700, 760], 88],
    ["down from the cliff onto the stage's low boards", [744, 88], [742, 690], 144],
  ],
};

const ELEPHANT = {
  label: 'the Stone Elephant',
  place: { scene: 'elephant', left: -296 },
  ways: [
    ['the whole zone, over the gallery', 10, 1140, null, HIGH, [104, 184]],
    ['the whole zone back', 1140, 10, null, LOW, [120, 184]],
    ['the gallery under the first terrace', 170, 360, 184, LOW, [184, 184]],
    ["the gallery's roof", 162, 300, 104, LOW, [104, 112]],
  ],
  climbs: [
    ["onto the gallery's roof", [140, 128], [142, 190], 104],
    ['straight up onto the ruined pillar', [310, 184], [310, 310], 135],
    ["from the pillar onto the gallery's roof", [312, 135], [308, 260], 104],
    ['back up onto the second terrace', [824, 160], [822, 780], 128],
    ["up the tower's stairs", [900, 184], [902, 950], 152],
  ],
};

const CROWN = {
  label: 'the Open Crown',
  place: { scene: 'crown', left: -296 },
  ways: [
    ['the whole zone, to the shrine', 10, 1190, null, LOW, [120, 184]],
    // the fight's own left edge
    ['the whole bowl back', 1190, 310, null, LOW, [120, 184]],
    ["the crown's rim from within", 224, 10, null, LOW, [120, 184]],
  ],
  climbs: [
    ['straight up onto the near beam', [350, 184], [350, 350], 172],
    ['straight up onto the far beam', [713, 184], [713, 713], 172],
  ],
};

export const KULEN_ROUTES = [TRAIL, RIVER, CAVE, FALLS, ELEPHANT, CROWN];
