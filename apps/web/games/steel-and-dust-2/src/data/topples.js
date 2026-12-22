// a bare tower shell, a pier or a dead tree the raiders keep from falling with timber shores: the
// first shore knocked out makes it lean, the last makes it give way and come down along `length`,
// on everyone under it; over a gap it lies there as the bridge. All in ticks and road pixels
export const TOPPLE = {
  // the rest of its shores cannot be struck this long after one goes, so the warning is always seen
  guard: 24,
  // a leaning one rocks on its foot this long after its shore goes
  rock: 20,
  // from its last shore's going to the start of its fall, unless it has a `give` of its own
  give: 22,
  fall: 34,
  // it strikes from this far over its walk line to this far under it
  over: 36,
  under: 72,
};

// the first blows at a waking boss land right by a shore, and would spend its pier before the player has
// seen what it is for: the shores kept for him hold this long from his waking, wherever he is by
// then; a blow before that shakes dust from them, once in so many ticks
export const KEPT = { ticks: 120, every: 12 };

// a shore's own box, and the trunk of one that stands on none, `behind` the edge it falls from
export const SHORE = { halfWidth: 10, height: 55 };
export const TRUNK = { halfWidth: 10, height: 104, behind: 10 };

// enough to flatten the biggest raider under it; the hero only takes a knock, a boss a real wound
export const TOPPLE_HIT = {
  raider: { damage: 120, knockback: [1.4, -2.6], knockdown: true, hitstop: 10, hitstun: 30 },
  boss: { damage: 24, knockback: [0, 0], hitstop: 12, hitstun: 30 },
  hero: { damage: 20, knockback: [1.4, -2.6], knockdown: true, hitstop: 8, hitstun: 26 },
};

// what it is made of: the pieces that fly off it, the water it throws up, how it sounds, and its dust, a cloud `every` so far
// along it, `sunk` so far under its walk line, give or take `uneven`. Wood breaks into `splinters`, its dust set out by
// hand (deadwood-fall.js)
const BRICK = {
  debris: 'brickDebris',
  splash: 'spSplash',
  groan: 'towerGroan',
  land: ['towerFall'],
  dust: { every: 26, sunk: 6, uneven: 14 },
};
const WOOD = {
  debris: 'deadwoodDebris',
  splash: 'spSplash',
  groan: 'creak',
  land: ['timber', 'boom'],
  splinters: true,
};

export const stuffOf = ({ look }) => (look === 'tree' ? WOOD : BRICK);

export const giveOf = ({ give = TOPPLE.give }) => give;

// it starts to go over slower than a plain drop: its share of the fall to the power of 2.25, by roots,
// as `**` rounds its last bit otherwise on another processor and a recorded run must replay on all
const easedOver = (share) => share * share * Math.sqrt(Math.sqrt(share));

// how far over it has come, 0 upright on its lean to 1 flat
export function toppleProgress(topple) {
  if (topple.state === 'down') {
    return 1;
  }

  return topple.state === 'falling' ? easedOver(Math.min(1, topple.time / TOPPLE.fall)) : 0;
}

export function toppleSpan({ x, length, direction }) {
  return direction < 0 ? { from: x - length, to: x } : { from: x, to: x + length };
}
