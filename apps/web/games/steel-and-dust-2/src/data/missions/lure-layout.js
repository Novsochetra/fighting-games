import { GROUND_Y } from '../../config.js';

const stopAt = (left, { at, rise, until, behind }) => ({
  x: left + at,
  y: GROUND_Y - rise,
  ...(until !== undefined && { until }),
  ...(behind && { behind }),
});

// a zone's `lure`: { from, stops: [{ at, rise, until, behind }], out }, her light going on before the
// heroes from `from` to the wall at `out`. She waits at each stop till a hero is near and then until
// its loot is taken (`until: 'loot'`), its stones have fallen (`'stones'`), raiders have run from her
// (`'fright'`) or so many ticks have passed. A stop `behind` keeps her behind the zone's own pillars
// and decks
export const layoutLures = (zoneSpecs, zones) =>
  zoneSpecs.flatMap(({ lure }, zone) => {
    const { left } = zones[zone];

    return lure
      ? [
          {
            zone,
            from: left + lure.from,
            stops: lure.stops.map((stop) => stopAt(left, stop)),
            out: left + lure.out,
          },
        ]
      : [];
  });

// a zone's `lureBelow`: [{ from, to, rise }], her light far down in a bay between two walls
export const layoutLuresBelow = (zoneSpecs, zones) =>
  zoneSpecs.flatMap(({ lureBelow = [] }, zone) =>
    lureBelow.map(({ from, to, rise }) => ({
      zone,
      from: zones[zone].left + from,
      to: zones[zone].left + to,
      y: GROUND_Y - rise,
    })),
  );
