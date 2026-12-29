import { PAINTED_BACKDROPS } from '../../data/backdrops/index.js';
import { missionAt } from '../../data/missions/index.js';
import { nextMission } from '../../data/missions/road.js';
import { batStreamPieces } from './bat-stream/stream-art.js';
import { floodPieces } from './flood/flood-art.js';
import { loadPaintedBackdrop } from './painted-backdrop.js';
import { zoneScenePieces } from './zone-scenes.js';
import { ridePieces } from '../ride/ride-art.js';
import { tilePieces } from '../tiles/tile-kits.js';
import { topplePieces } from './topple-art.js';

// each mission's painted layers are loaded once a visit: ahead of time while the mission before it is
// fought, or the first time the mission is drawn
export function backdropFor(view, themeId) {
  view.backdrops[themeId] ||= loadPaintedBackdrop(view.roadLoaders, PAINTED_BACKDROPS[themeId]);

  return view.backdrops[themeId];
}

export function backdropPieces(backdrop) {
  const {
    layers,
    fronts,
    ground,
    cliff,
    deep,
    lake,
    gully,
    zoneScenes,
    zoneGrounds,
    rides,
    tiles,
    topples,
  } = backdrop;

  return [
    ...layers,
    ...fronts,
    ground,
    cliff,
    deep,
    deep?.face,
    deep?.breach,
    lake?.water,
    lake?.front,
    gully,
    ...Object.values(zoneGrounds ?? {}).flatMap((strip) => [strip, strip.cliff]),
    ...zoneScenePieces(zoneScenes),
    ...ridePieces(rides),
    ...tilePieces(tiles),
    ...floodPieces(backdrop.flood),
    ...topplePieces(topples),
    ...batStreamPieces(backdrop.bats),
  ].filter(Boolean);
}

const allIn = new WeakSet();

// every frame asks, and a road may have over a thousand pictures, none of which ever comes unsettled
export function backdropSettled(backdrop) {
  if (!allIn.has(backdrop) && backdropPieces(backdrop).every((piece) => piece.settled)) {
    allIn.add(backdrop);
  }

  return allIn.has(backdrop);
}

// a run holds the road it is on and the one it goes to, never every road it has been down: each is
// some two thousand pictures more, and nothing else ever lets go of them
function keepRoads(view, missionIndex) {
  if (view.roadsKeptFor === missionIndex) {
    return;
  }

  view.roadsKeptFor = missionIndex;

  const next = nextMission(missionIndex);
  const kept = [missionIndex, ...(next === undefined ? [] : [next])];
  const themes = new Set(kept.map((index) => missionAt(index).theme));

  for (const theme of Object.keys(view.backdrops)) {
    if (!themes.has(theme)) {
      delete view.backdrops[theme];
    }
  }
}

// a mission is drawn and its clock runs only once its own road is in; then the next mission's road
// starts loading, so walking on to it rarely has to wait
export function missionRoadLoaded(view, missionIndex) {
  keepRoads(view, missionIndex);
  if (!backdropSettled(backdropFor(view, missionAt(missionIndex).theme))) {
    return false;
  }

  const next = nextMission(missionIndex);
  if (next !== undefined) {
    backdropFor(view, missionAt(next).theme);
  }

  return true;
}
