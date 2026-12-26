import { sheet } from './enemy-sheet.js';
import { FALSE_NAGA_BOSS, FALSE_NAGA_STRIPS } from './false-naga-sheet.js';
import { bareStrip, PROW_SHEET_STRIPS } from './types/prow-raiders.js';

const REACHING = { frameWidth: 160, frameHeight: 96, feetX: 72, feetY: 92 };

// taller, for the paddle swung straight up over his head
const PADDLE = { frameWidth: 160, frameHeight: 118, feetX: 72, feetY: 110 };

// `looks` holds the other looks a raider may go on in, without his board or with a worn one: strips of
// the same sheet under the names the game asks for
function prowSheet() {
  const own = sheet('prow.png', PROW_SHEET_STRIPS, PADDLE);
  const bare = Object.keys(own.strips).filter((strip) => own.strips[bareStrip(strip)]);
  const strips = bare.map((strip) => [
    strip,
    { ...own.strips[bareStrip(strip)], drawn: bareStrip(strip) },
  ]);

  const { dead, reel } = own.strips;
  const falls = { ko: { ...dead, drawn: 'dead' }, dead, reel };
  const wornOf = (strip) => ({ ...own.strips[`worn-${strip}`], drawn: `worn-${strip}` });

  // at these ticks a frame his planted foot keeps its place on the road
  return {
    ...own,
    strips: { ...own.strips, ko: dead },
    pace: { walk: 9 },
    looks: {
      bare: { pace: { walk: 6 }, strips: { ...Object.fromEntries(strips), ...falls } },
      worn: {
        pace: { walk: 9 },
        strips: { ...own.strips, ko: falls.ko, hop: wornOf('hop'), rush: wornOf('rush') },
      },
    },
  };
}

// two river raiders leaping aboard a hoist (sim/stage/ride-leap.js)
export const LEAP_SHEET = 'boarders';

export const NEAK_PEAN_SHEETS = {
  prow: prowSheet(),
  [LEAP_SHEET]: sheet(
    'boarders.png',
    'diverWait 4, diverLeap 7, oarsmanWait 4, oarsmanLeap 7',
    REACHING,
  ),
  falseNaga: sheet('falseNaga.png', FALSE_NAGA_STRIPS, FALSE_NAGA_BOSS),
};
