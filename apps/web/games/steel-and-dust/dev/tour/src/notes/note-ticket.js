import { zoneIndexAt } from '../timeline/road.js';

const LONGEST_TITLE = 90;

function titleOf(words) {
  const [line] = words.trim().split('\n');

  return line.length > LONGEST_TITLE ? `${line.slice(0, LONGEST_TITLE - 1).trimEnd()}…` : line;
}

function pieceLines(pieces) {
  return pieces.length ? pieces.map((piece) => `- ${piece}`) : ['- none the editor can pick'];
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
      `**On the road:** x ${left} to ${right}, y ${area.top} to ${area.top + area.height} from the top of the view`,
      '',
      '**Pieces in the box:**',
      ...pieceLines(pieces),
    ].join('\n'),
  };
}
