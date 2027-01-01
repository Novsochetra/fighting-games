import { GROUND_Y } from '../../config.js';

const rowOf = (rise) => (rise === null ? null : GROUND_Y - rise);

// a zone's `flood` may hold `basins`, [from, to, level, look]: water of its own height between two
// walls, `from` and `to` offsets from the zone's left wall, `level` a rise like the flood's, or a
// list of them, one for the start and one after each wave; null is dry. Its `look` is the flood's
// (`look`, `glints`, `shade`) where it is not the zone's own; `over`, the water lies before the
// ground under it too, as a lake's does, and not only before what stands in it; `falls` false, no
// fall is drawn where it ends over lower water, as the zone hangs a picture of its own there; `back`
// false, no face of water is drawn behind what stands in it, as the zone's own picture shows it;
// `within`, it is a place further in on the zone's own water, whose line is the only one drawn: it
// lies higher on the screen as it is further off, and those in it are cut and wetted there; `open`, it
// goes on past its ends as the zone's own picture shows it, so no shade closes it there; `bank`
// 'left', whoever falls in is set down on that side of it, and never on the nearer one; `costs`, what
// a hero loses who falls in, where it is not what every other water takes; `hidden`, so many px from its
// left wall lie behind something of the zone's own picture, and no water is drawn over that
export function layoutBasins(basins, left) {
  return basins.map(([from, to, level, look = {}]) => ({
    ...look,
    from: left + from,
    to: left + to,
    levels: (Array.isArray(level) ? level : [level]).map(rowOf),
  }));
}

export const floodsGap = (flood, [from, to]) =>
  Boolean(flood?.levels || flood?.basins?.some((basin) => basin[0] < to && basin[1] > from));
