import { missionAt } from '../data/missions/index.js';
import { nextMission } from '../data/missions/road.js';
import { ROAD_SHEETS } from '../data/road-sheets.js';
import { hasOwn } from '../lib/objects.js';
import { releaseSheet, requestSheet } from './load-sheets.js';

const kindsOf = ({ fxSheets, propSheets, boatSheets, lakeSheets }) => [
  fxSheets,
  propSheets,
  boatSheets,
  lakeSheets,
];

function ownSheets(view, missionIndex) {
  const names = ROAD_SHEETS[missionAt(missionIndex).theme] ?? [];

  return kindsOf(view).flatMap((sheets) =>
    names.filter((name) => hasOwn(sheets.files, name)).map((name) => [sheets, name]),
  );
}

function letGoOfOthers(view, kept) {
  const names = new Set(kept.map(([, name]) => name));
  const others = Object.values(ROAD_SHEETS)
    .flat()
    .filter((name) => !names.has(name));

  kindsOf(view).forEach((sheets) => others.forEach((name) => releaseSheet(sheets, name)));
}

// a sheet stays decoded for as long as it is held, and one road's own can be 31 MB of a phone's
// memory: a run holds those of the road it is on and of the one it goes to
export function keepRoadSheets(view, missionIndex) {
  if (view.roadSheets.mission !== missionIndex) {
    const needed = ownSheets(view, missionIndex);
    const next = nextMission(missionIndex);
    const upcoming = next === undefined ? [] : ownSheets(view, next);

    view.roadSheets = { mission: missionIndex, needed, upcoming };
    letGoOfOthers(view, [...needed, ...upcoming]);
    needed.forEach(([sheets, name]) => requestSheet(sheets, name));
  }

  return view.roadSheets;
}

// the next road's sheets wait, or they would slow down the ones the player is waiting for
export function roadSheetsSettled(view, missionIndex) {
  const { needed, upcoming } = keepRoadSheets(view, missionIndex);
  const settled = needed.every(([sheets, name]) => sheets.settled[name]);
  if (settled) {
    upcoming.forEach(([sheets, name]) => requestSheet(sheets, name));
  }

  return settled;
}
