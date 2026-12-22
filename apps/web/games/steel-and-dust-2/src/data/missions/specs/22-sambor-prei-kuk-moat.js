import { colsFrom, deck, groundOf, masses, roof } from './22-sambor-prei-kuk-kit.js';
import { MOAT_DRESS } from './22-sambor-prei-kuk-moat-dress.js';
import { MOAT_LIGHTS } from './22-sambor-prei-kuk-moat-lights.js';
import { cover, hide } from './22-sambor-prei-kuk-tells.js';

const col = colsFrom(12);

const GROUND = [
  // the road in from the raft: the quay slipped into a hump over its old arch, then a dip where its
  // coping broke out
  [-10, 8],
  [-9, 16],
  [-6, 8],
  [-5, -8],
  [-3, 0],
  [1, 8],
  [2, 16],
  [3, 24],
  // the moat's floor, waded under the causeway's arches, the broken span and the gate's culvert
  [8, -16],
  // the broken span: a heap of its fallen arch, then the last pier standing
  [20, 8],
  [22, 24],
  [24, -16],
  // the quay the tower shell stands on, so it stands whole under the sky, and the inner arm
  [36, 16],
  [38, -16],
  // the court of the eight-sided tower: the shell's landing and the enclosure's floor, the shelf
  // the tower's candles stand on over its drain, and down to the marsh
  [47, 16],
  [57, 32],
  [61, 24],
  [62, 8],
  // the marsh's banks and the treads up out of it
  [63, 0],
  [64, -16],
  [66, 0],
  [67, 8],
  [68, 16],
  [69, 24],
  [70, 32],
  [71, 40],
];

export const MOAT_CAUSEWAY = {
  label: 'Moat and Causeway',
  scene: 'moat',
  screens: 3,
  tiles: 'sp-moat',
  ground: groundOf(col, GROUND, { before: 0, end: 1152 }),
  shallows: [
    [col(8), col(36)],
    [col(38), col(47)],
    [col(63), col(67)],
  ],
  // under the shelf before the tower, the court's old drain, where a lamp still burns
  hollows: masses(col, [
    [57, 58, 16, -16],
    [58, 60, 8, -16],
    [60, 61, 16, -16],
  ]),
  platforms: [
    // the raiders' bamboo lookout over the landing, then the causeway on its arches
    deck(col, [3, 7], 72, { kind: 'spBamboo64', roof: true }),
    roof(col, [8, 18], 48),
    roof(col, [26, 36], 48),
    // the raiders' boards over the flying palace wall, where a Brick Hod keeps watch: nobody stands on
    // the wall itself, as it is holy
    deck(col, [26, 36], 96, { kind: 'spMoatStage160', roof: true }),
    // the court's enclosure wall, and the raiders' trestle on it against the tower
    roof(col, [49, 55], 64, { depth: 8 }),
    deck(col, [50, 53], 104, { kind: 'spTrestle48', roof: true }),
    deck(col, [63, 67], 8, { kind: 'spBoardwalk64' }),
  ],
  // the enclosure wall-walk's lintel, broken in points over the bay
  blocks: masses(col, [
    [49, 50, 56, 48, { solid: true }],
    [54, 55, 56, 48, { solid: true }],
  ]),
  backs: masses(col, [
    [49, 55, 56, 16],
    [57, 61, 24, -16],
  ]),
  topples: [
    {
      at: col(38),
      top: 16,
      length: 144,
      look: 'shell',
      give: 42,
      deck: 'spShellBridge',
      shores: [{ at: col(40.5) }, { at: col(43) }],
    },
  ],
  covers: [
    cover(col(4.25), 'canoe'),
    cover(col(27), 'laterite', 64),
    cover(col(15.5), 'doorframe', 'top'),
  ],
  dress: MOAT_DRESS,
  lights: MOAT_LIGHTS,
  breakables: [
    [col(6), 'gourds', 'top'],
    [col(10.5), 'crate', 'top'],
    [col(21.5), 'basket'],
    [col(31), 'sack', 'top'],
    [col(56), 'pot'],
  ],
  // on the marsh's near bank and the boardwalk, which lie on one level
  fences: [[1034, 8]],
  waves: [
    { ...hide(['knife', 'grunt', 'bomber'], col(4.25)), at: col(2) },
    {
      ...hide(['assassin', 'shield', 'knife'], col(27)),
      at: col(22),
      standing: [['hodman', col(33)]],
    },
    // the first Shore Man minds the leaning shell
    {
      kinds: ['knife', 'shield'],
      from: 'right',
      at: col(33),
      standing: [['shorer', col(42), -16]],
    },
    // in from the causeway, as the raiders' palisade still shuts the other side
    {
      kinds: ['shield', 'hauler', 'assassin', 'knife'],
      from: 'left',
      at: col(53),
      standing: [['hodman', col(52), 104]],
    },
  ],
};
