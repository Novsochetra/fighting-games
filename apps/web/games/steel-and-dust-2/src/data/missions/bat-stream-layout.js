import { GROUND_Y } from '../../config.js';
import { BAT_STREAM, FIRE_KINDS } from '../bat-stream.js';
import { groundAt } from './terrain.js';

const spansOf = (spans = [], left) => spans.map(([from, to]) => [left + from, left + to]);

// a zone's `batStream`: flurries of bats that cross it while a wave fights there, the first `first`
// ticks into the wave and then every `every`, each for `lasts` (neither: only those that are called).
// `waves` names the waves they come in (all of them without it), `calls` [{ at, lasts?, warn? }] the
// ones that come once, as a hero passes that offset, `lee` [from, to] the spots behind something
// solid. In a `sky` zone they only cross the sky: no dark and no push
export function layoutBatStream(spec, left) {
  const { first = null, every = null, lasts = BAT_STREAM.lasts, waves = null } = spec;

  return {
    first,
    every,
    lasts,
    waves,
    sky: Boolean(spec.sky),
    push: spec.push ?? BAT_STREAM.push,
    lee: spansOf(spec.lee, left),
    calls: (spec.calls ?? []).map((call) => ({ ...call, at: left + call.at })),
  };
}

// one of a zone's `fires`: { x, kind, rise?, round? }, `x` from its left wall, standing on the ground
// there, or on what is walked at `rise` over the road, or hung or fixed `up` over that floor
function placeFire(fire, { left, terrain, zone }) {
  const { x: offset, kind = 'torch', rise, up = 0 } = fire;
  const { flame, round } = FIRE_KINDS[kind];
  const x = left + offset;
  const floor = rise === undefined ? groundAt(terrain, x) : GROUND_Y - rise;
  const foot = floor - up;

  return {
    x,
    y: foot,
    kind,
    zone,
    round: fire.round ?? round,
    flameY: foot - flame,
    floor,
    unseen: Boolean(fire.unseen),
  };
}

// where the bats cross, a campfire is a fire to stand by as well; the road draws it itself
const hearthsOf = ({ batStream, campfires = [] }) =>
  batStream ? campfires.map((spot) => ({ x: [spot].flat()[0], kind: 'hearth', unseen: true })) : [];

export function layoutFires(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, zone) =>
    [...(spec.fires ?? []), ...hearthsOf(spec)].map((fire) =>
      placeFire(fire, { left: zones[zone].left, terrain, zone }),
    ),
  );
}
