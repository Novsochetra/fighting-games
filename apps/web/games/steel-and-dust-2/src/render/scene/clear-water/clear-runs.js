import { isDry } from '../../../data/missions/basins.js';
import { floodRuns } from '../flood/flood-runs.js';
import { seenOf } from './clear-sheets.js';

// seen into, more of a water's face shows behind what stands in it than a flood's; a lake's band
// lies as wide as ever, for the boats in it
const LIFT = 6;

export const runsIn = ({ game, cameraX }) =>
  floodRuns(game.terrain, cameraX).map((run) => ({ ...run, lift: Math.max(run.lift, LIFT) }));

export const wetRuns = (scene) =>
  runsIn(scene)
    .filter(({ flood }) => !isDry(flood))
    .map((run) => (run.flood.basin ? seenOf(run) : run))
    .filter(({ from, to }) => to > from);

// a basin that is a place on its zone's own water has no line and no face of its own
export const isApart = ({ flood }) => !flood.within;

const without = (run, { from, to }) =>
  [
    { ...run, to: Math.min(run.to, from) },
    { ...run, from: Math.max(run.from, to) },
  ].filter((part) => part.to > part.from);

export function openRuns(scene) {
  const runs = runsIn(scene).filter(isApart);
  const basins = [...new Set(runs.map(({ flood }) => flood))].filter(({ basin }) => basin);
  const hides = (basin, row) => !isDry(basin) || row < basin.bed;

  return runs
    .filter(({ flood }) => !flood.basin)
    .flatMap((run) =>
      basins
        .filter((basin) => hides(basin, run.row))
        .reduce((parts, basin) => parts.flatMap((part) => without(part, basin)), [run]),
    );
}
