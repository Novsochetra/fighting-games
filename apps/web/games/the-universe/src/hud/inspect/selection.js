import { SHIP } from '../../view/chart.js';
import { galaxyTarget, planetTarget, starTarget } from './targets.js';

export function pickedOnMap({ chart }) {
  if (chart.level === 'stars') {
    return chart.sel && chart.sel.id !== SHIP ? starTarget(chart.sel) : null;
  }

  return galaxyTarget(chart.level === 'universe' ? chart.gsel : chart.g);
}

export function chooseOnMap({ chart }, { kind, thing }) {
  if (kind === 'galaxy') {
    chart.selectGalaxy(thing);
  }

  if (kind === 'star') {
    chart.select(thing);
  }
}

export function isGone(ui, target) {
  if (target.kind !== 'planet') {
    return false;
  }

  const planet = ui.g.planets?.[target.index];

  return !planet || planet.lost || planetTarget(planet, ui.s.star).key !== target.key;
}
