import { floorBelow, groundAt } from '../../sim/stage/terrain.js';

// the underside a hanging piece hangs from: the lowest block, ledge or hollow over the spot, if any
function undersideAt(masses, x) {
  const over = masses.filter((mass) => x >= mass.from && x < mass.to);

  return over.reduce(
    (lowest, mass) => (lowest === null || mass.bottom > lowest.bottom ? mass : lowest),
    null,
  );
}

// a hanging piece ends well clear of whatever is under it
const CLEAR = 24;

const FLOORS = {
  ground: (dress, { terrain }) => groundAt(terrain, dress.x),
  top: (dress, { terrain }) => floorBelow(terrain, dress.x, -Infinity),
  hang: (dress, { masses }) => undersideAt(masses, dress.x)?.bottom ?? null,
  sky: () => 0,
};

const HANGING = new Set(['hang', 'sky']);

function floorUnder(dress, { terrain, masses }, top) {
  const over = dress.on === 'hang' ? undersideAt(masses, dress.x) : null;

  return over?.floor ?? floorBelow(terrain, dress.x, top + 1);
}

// a piece stands on its floor, centred on its spot or with its left edge there (`anchor:
// 'left'`), `sink` rows into it; one that hangs hangs from its top centre (`lift` rows up into
// what it hangs from), swaying, knowing how
// far it may reach and stay clear of the floor or deck under it (`reach`), and one meant to hang
// where nothing is overhead is not hung at all
export function placeDress(dress, art, road) {
  const { width, height } = art.image;
  const under = FLOORS[dress.on](dress, road);
  if (under === null) {
    return null;
  }

  const floor = under - dress.raise;

  const left = Math.round(art.anchor === 'left' ? dress.x : dress.x - width / 2);
  const hanging = HANGING.has(dress.on);
  const top = hanging ? floor - (art.lift ?? 0) : floor - height + (art.sink ?? 0);
  const below = hanging ? floorUnder(dress, road, top) : null;
  const reach = hanging ? Math.min(height, below - CLEAR - top) : height;

  return { art, left, top, reach, behind: dress.behind || Boolean(art.behind), sways: hanging };
}

// a hanger is never cut short: of its kind (`hang-root`, `hang-root-104`, …) the tallest that
// ends clear of what is under it hangs there, and if none fits, none does
export function placeHanger(dress, { terrain, masses, pieces }) {
  const road = { terrain, masses };
  const placed = placeDress(dress, pieces[dress.name], road);
  if (!placed?.sways || placed.reach >= placed.art.image.height) {
    return placed;
  }

  const kind = dress.name.replace(/-\d+$/, '');
  const fitting = Object.entries(pieces)
    .filter(([name, art]) => name.replace(/-\d+$/, '') === kind && art.ready)
    .map(([, art]) => art)
    .filter((art) => art.image.height <= placed.reach)
    .sort((first, second) => second.image.height - first.image.height);

  return fitting.length ? placeDress(dress, fitting[0], road) : null;
}

// the lamps and flames among the pieces glow in the scene's halo, each breathing on its own beat
export function dressLights(placed) {
  return placed.flatMap(({ art, left, top }) =>
    (art.lit ?? []).map(([x, y]) => [left + x, top + y]),
  );
}
