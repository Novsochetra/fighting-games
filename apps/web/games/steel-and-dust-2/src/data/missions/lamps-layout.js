import { GROUND_Y } from '../../config.js';

// a zone's `lamps`: [[offset, rise], ...], where each raider's flame burns, left to right. The lights
// of its scene and the loops of its flames belong to one by its place here (`lamp: 0`), and burn as it
// does. Where a zone says `lampsOut` they go out one by one from the right once the heroes are there,
// and its `gateLamp` ([offset, rise]; `lamp: 'gate'`) stays dark till its boss is beaten
export function layoutLamps(zoneSpecs, zones) {
  return zoneSpecs.flatMap(({ lamps = [], lampsOut = false, gateLamp }, zone) => {
    const { left } = zones[zone];
    const flame = ([offset, rise], place) => ({
      zone,
      left,
      place,
      x: left + offset,
      y: GROUND_Y - rise,
    });
    const inTurn = (index) => (lampsOut ? { turn: lamps.length - 1 - index } : {});

    return [
      ...lamps.map((spot, index) => ({ ...flame(spot, index), ...inTurn(index) })),
      ...(gateLamp ? [flame(gateLamp, 'gate')] : []),
    ];
  });
}
