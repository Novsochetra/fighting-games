import { gridOf } from './26-phnom-banan-grid.js';

const { at } = gridOf(12);

// let into the wall under a landing: `down` px from the walk line to the piece's foot
const inWall = (x, name, down) => [x, name, -down];

// over the line where the bridge's laterite meets the bank's river stones: the zone before draws the
// half that lies on its side
const FALLEN_STONES = [-148, 'wf-laterite-r', -40];
const FROM_BANK = 1260;

export const STAIR_APPROACH = [FALLEN_STONES].map(([offset, ...rest]) => [
  offset + FROM_BANK,
  ...rest,
]);

const BRIDGE = [
  [-79, 'wf-laterite', -64],
  FALLEN_STONES,
  [at(-9) - 2, 'st-naga-bridge'],
  [at(0) - 2, 'st-frangipani-old', 'behind'],
];

const PLAZA = [
  [65, 'st-naga-first'],
  [196, 'st-macaque-sit', 43],
  [134, 'tw-marigold-pot'],
  [48, 'offering-tray'],
];

const FIRST_LANDING = [
  [at(18) + 6, 'st-frangipani', 'behind'],
  [at(21) + 4, 'st-macaque-eat', 'top'],
];

const GALLERY = [[at(35) - 2, 'st-gallery'], inWall(at(36) + 4, 'st-wall-roots', 88)];

const DRAIN = [
  inWall(at(27) - 1, 'st-spout', 44),
  [at(54), 'st-finial', 'top'],
  inWall(at(60) + 14, 'st-spout', 46),
  inWall(at(63) - 4, 'st-buttress', 92),
  inWall(1056, 'wf-laterite-fern', 96),
  inWall(1128, 'wf-laterite-r', 96),
  inWall(368, 'wf-laterite', 80),
  inWall(688, 'wf-laterite-fern', 80),
];

const CAMP = [
  [at(57) - 8, 'st-naga-last'],
  [at(66) + 14, 'st-shelter'],
  [at(67), 'bedrolls'],
  [at(73) + 8, 'raider-gong'],
  [at(75) + 6, 'st-cooking-fire'],
  inWall(at(74) + 6, 'st-lamp-niche', 60),
  inWall(at(79), 'st-vine', 106),
  [at(80) + 8, 'st-toll-bar'],
  // over the end of the wall, where the cliff path begins
  inWall(1378, 'st-vine', 104),
];

export const STAIR_DRESS = [...BRIDGE, ...PLAZA, ...FIRST_LANDING, ...GALLERY, ...DRAIN, ...CAMP];

export const STAIR_LIGHTS = [
  // the sun in the gallery's arch lies on the plinth
  {
    kind: 'wash',
    from: at(42),
    to: at(47),
    topRise: 58,
    bottomRise: 44,
    color: 'gold',
    alpha: 0.1,
  },
  // the cooking fire's round
  {
    kind: 'wash',
    from: at(73),
    to: at(79),
    topRise: 104,
    bottomRise: 64,
    color: 'amber',
    alpha: 0.08,
  },
];
