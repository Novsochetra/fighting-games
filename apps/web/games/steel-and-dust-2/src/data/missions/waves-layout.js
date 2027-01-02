// a spec's wave is its raiders' kinds, or an ambush of them (ambushes.js), or either at a place
const waveOf = (spec) =>
  Array.isArray(spec) ? { kinds: spec, ambush: null } : { ambush: null, ...spec };

const coverOn = (cover, left) =>
  Array.isArray(cover) ? cover.map((at) => left + at) : left + cover;

// a raider of the wave who stands somewhere from the start: [kind, offset], on the top of whatever is
// there, or [kind, offset, raise], on the first surface no higher than `raise` over the road
const postOn = ([kind, at, raise], left) => ({
  kind,
  x: left + at,
  ...(raise !== undefined && { raise }),
});

const postsOn = ({ standing }, left) =>
  standing && { standing: standing.map((post) => postOn(post, left)) };

// what a wave writes as offsets from its zone's left wall, found on the road; `lockAt` is the left edge
// of the screen the last one is fought on (lock-screen.js)
function placesOf(wave, left) {
  const { cover, spots, fromNormal, earth, lockAt, atLatest } = wave;

  return {
    ...(cover !== undefined && { cover: coverOn(cover, left) }),
    ...(spots && { spots: spots.map((at) => left + at) }),
    ...postsOn(wave, left),
    ...(fromNormal && { fromNormal: { ...fromNormal, ...postsOn(fromNormal, left) } }),
    ...(earth && { earth: earth.map((span) => span.map((x) => left + x)) }),
    ...(lockAt !== undefined && { lockAt: left + lockAt }),
    ...(atLatest && { atLatest: { ...atLatest, at: left + atLatest.at } }),
  };
}

// a wave may name its own place, `at` from the zone's left wall, so it fights on the run it was
// drawn for; the others are spread evenly from the zone's start to its last screen
export function spreadWaves(waves, { left, from, to }) {
  return waves.map((spec, i) => {
    const wave = waveOf(spec);
    const spread =
      waves.length > 1 ? Math.round(from + ((to - from) * i) / (waves.length - 1)) : from;

    return {
      ...wave,
      ...placesOf(wave, left),
      at: wave.at === undefined ? spread : left + wave.at,
      lock: wave.lock ?? i === waves.length - 1,
    };
  });
}

// a boss may sleep on (`bossWakes`, ticks) before he is met, or come in from a side of his own
// (`bossFrom`, 'left' or 'right'). After waves of his zone's own he may be met from a place further back
// (`bossMetFrom`), and the screen goes on to his ground (`bossLocksAt`, its left edge)
export const bossWave = ({ boss, bossWaitsAt, bossWakes, bossFrom, ...spec }, left) => ({
  kinds: [boss],
  ...(bossWaitsAt === undefined && bossFrom && { from: bossFrom }),
  ...(bossWaitsAt !== undefined && { waitsAt: left + bossWaitsAt }),
  ...(bossWaitsAt !== undefined && bossWakes && { wakes: bossWakes }),
  ...(spec.bossMetFrom !== undefined && { at: spec.bossMetFrom }),
  ...(spec.bossLocksAt !== undefined && { lockAt: spec.bossLocksAt }),
});
