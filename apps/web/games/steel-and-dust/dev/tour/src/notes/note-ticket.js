import { rideName, zoneIndexAt } from '../timeline/road.js';

const LONGEST_TITLE = 90;

function titleOf(words) {
  const [line] = words.trim().split('\n');

  return line.length > LONGEST_TITLE ? `${line.slice(0, LONGEST_TITLE - 1).trimEnd()}…` : line;
}

function pieceLines(pieces) {
  return pieces.length ? pieces.map((piece) => `- ${piece}`) : ['- none the editor can pick'];
}

const rowsOf = ({ top, height }) => `y ${top} to ${top + height} from the top of the view`;

// a ride shows a picture of the way between two zones, which stands nowhere on the road
export function rideTicket({ mission, words, area, ride }) {
  const [left, ahead] = mission.zones.slice(ride.zone, ride.zone + 2);
  const { exit } = left;
  const way = `${rideName(exit).toLowerCase()} from ${left.label} to ${ahead.label}`;
  const tick = Math.round(ride.share * exit.ride);

  return {
    title: `Tour note: ${titleOf(words)} (${mission.number} ${mission.name}, ${way})`,
    description: [
      words.trim(),
      '',
      `**Where:** mission ${mission.number} ${mission.name}, the ${way}`,
      `**On the ride:** ${Math.round(ride.share * 100)}% of the way, tick ${tick} of ${exit.ride}`,
      `**Ride art:** ${exit.art ?? 'none of its own'}`,
      `**In the view:** x ${area.left} to ${area.left + area.width}, ${rowsOf(area)}`,
    ].join('\n'),
  };
}

// what whoever fixes the note needs to find the spot again: `area` is the box in the view, whose
// left edge stands at `cameraX` on the road
export function noteTicket({ mission, words, area, cameraX, pieces }) {
  const left = Math.round(cameraX) + area.left;
  const right = left + area.width;
  const zoneIndex = zoneIndexAt(mission, left + area.width / 2);
  const zone = mission.zones[zoneIndex];
  const place = `${mission.number} ${mission.name}, ${zone.label}`;

  return {
    title: `Tour note: ${titleOf(words)} (${place})`,
    description: [
      words.trim(),
      '',
      `**Where:** mission ${mission.number} ${mission.name}, zone ${zoneIndex + 1} ${zone.label}`,
      `**In the zone:** x ${left - zone.left} to ${right - zone.left} from its left wall`,
      `**On the road:** x ${left} to ${right}, ${rowsOf(area)}`,
      '',
      '**Pieces in the box:**',
      ...pieceLines(pieces),
    ].join('\n'),
  };
}
