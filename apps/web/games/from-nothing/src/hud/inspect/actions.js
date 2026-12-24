import { backWords } from '../star-words.js';

const NEAR = 3.2;

function galaxyActions(ui, { thing: galaxy }) {
  const { chart, mode } = ui.g;

  if (mode !== 'map') {
    return [{ label: 'Fly there', run: () => ui.sailTo(galaxy) }];
  }

  const look = { label: 'See its stars', run: () => chart.setLevel('stars') };
  if (galaxy.key === ui.s.star.g) {
    return [look];
  }

  return [{ label: 'Travel there', run: () => ui.travelToGalaxy(galaxy) }, look];
}

function starActions(ui, { thing: star }) {
  const isHere = star.id === ui.s.star.id;

  if (ui.g.mode === 'map') {
    return [{ label: isHere ? backWords(star) : 'Travel there', run: () => ui.depart(star) }];
  }

  return isHere
    ? [{ label: 'See the whole system', run: () => ui.go(-1) }]
    : [{ label: 'Fly there', run: () => ui.sailTo(star) }];
}

function planetActions(ui, { index }) {
  const { alt, focus, mode, planets, travel } = ui.g;
  const planet = planets[index];
  const isNear = focus === index && !travel && (mode === 'orbit' || alt < planet.radius * NEAR);

  if (!isNear) {
    return [{ label: 'Fly there', run: () => ui.go(index) }];
  }

  return planet.kind === 'gas'
    ? [{ label: 'See the whole system', run: () => ui.go(-1) }]
    : [{ label: 'Land here', run: () => ui.land() }];
}

const ACTIONS = { galaxy: galaxyActions, star: starActions, planet: planetActions };

export const actionsFor = (ui, target) => ACTIONS[target.kind](ui, target);
