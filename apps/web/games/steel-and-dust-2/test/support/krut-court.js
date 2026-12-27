import { MISSIONS } from '../../src/data/missions/index.js';
import { layoutMission } from '../../src/data/missions/layout.js';
import { BANTEAY_SREI } from '../../src/data/missions/specs/20-banteay-srei.js';

// a court for Krut's fight that no road lists: two high perches, a low one before his niche, two stones
// to stand behind and a storm at each end, on the ground of the plan's court
const COURT = {
  boss: 'krut',
  label: 'Court',
  ground: [
    [-300, 0],
    [264, 0],
    [264, 8],
    [384, 8],
  ],
  perches: [
    { at: 84, rise: 72, high: true },
    { at: 238, rise: 72, high: true },
    { at: 172, rise: 32 },
  ],
  niche: { at: 172, rise: 35 },
  shelters: [
    [60, 116],
    [221, 261],
  ],
  storm: { left: 64, right: 84 },
  wind: {
    strength: 0,
    period: 420,
    gust: 120,
    warn: 70,
    cover: [
      [24, 58],
      [188, 220],
    ],
  },
};

const SPEC = {
  ...BANTEAY_SREI,
  name: 'Krut court',
  boss: 'krut',
  reinforcements: ['runner', 'shield'],
  zones: [COURT],
};

export const COURT_LEFT = 300;
const ROADS = MISSIONS.length;

// adds the court as the last mission and gives its index; `closeCourt` takes it away again, and a test that opened none may
// call it too
export function openCourt(more = {}) {
  const index = MISSIONS.length;
  MISSIONS.push(layoutMission({ ...SPEC, zones: [{ ...COURT, ...more }] }, index));

  return index;
}

export function closeCourt() {
  MISSIONS.length = ROADS;
}
