import { each, inWall, overLip, strew } from './20-banteay-srei-dress-kit.js';

const PETALS = ['terrace-5', 'terrace-9', 'terrace-6', 'terrace-5', 'terrace-0'];

const FIRST_TERRACE = [
  [28, 'treadwheel', 'behind'],
  [67, 'gantry-lift-top', 'behind'],
  ...strew(PETALS, [56, 290], 22),
  [88, 'terrace-4'],
  [96, 'terrace-7'],
  [136, 'offer-1'],
  [232, 'offer-8'],
  [270, 'terrace-8'],
  ...each('terrace-6', [134, 154], 'top'),
];

const LIBRARY_COURT = [
  [470, 'library', 'behind'],
  ...strew(PETALS, [312, 592], 24),
  [330, 'terrace-7'],
  [346, 'offer-5'],
  [440, 'terrace-2'],
  [472, 'terrace-7'],
  [528, 'offer-7'],
  ...strew(['terrace-6', 'terrace-9', 'terrace-5'], [452, 540], 22, 'top'),
  ...each('terrace-5', [374, 394], 'top'),
];

const TERRACE_FACE = [
  ...inWall([
    [296, 'band-lotus', 22],
    [344, 'band-rosette', 22],
    [400, 'false-window', 30],
    [452, 'band-lotus', 22],
    [520, 'band-rosette', 22],
    [580, 'moss-0', 18],
  ]),
  ...overLip([316, 498, 600], ['vine-0', 'vine-1'], [20, 30]),
];

const INNER_GATE = [
  ...each('torch', [700, 760]),
  ...strew(['terrace-10', 'terrace-5', 'terrace-3', 'terrace-6'], [612, 768], 20),
  [680, 'offer-2'],
];

export const TERRACE_DRESS = [...FIRST_TERRACE, ...LIBRARY_COURT, ...TERRACE_FACE, ...INNER_GATE];
