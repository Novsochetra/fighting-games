import { backWords } from '../star-words.js';

const NEAR = 3.2;

function isNearPlanet({ g: { alt, focus, mode, planets, travel } }, { index }) {
  return focus === index && !travel && (mode === 'orbit' || alt < planets[index].radius * NEAR);
}

const isAtStar = ({ g: game, s: state }, { thing: star }) =>
  game.mode !== 'deep' && star.id === state.star.id;

const IS_AT = { galaxy: () => false, star: isAtStar, planet: isNearPlanet };

export const canFlyTo = (ui, target) => !IS_AT[target.kind](ui, target);

function galaxyActions(ui, { thing: galaxy }) {
  const { chart, mode } = ui.g;

  if (mode !== 'map') {
    return [{ label: 'Fly there', run: () => ui.sailTo(galaxy) }];
  }

  const look = { label: 'See its stars', run: () => chart.setLevel('stars') };
  if (galaxy.key === ui.s.star.g) {
    return [look];
  }

  return [{ label: 'Fly there', run: () => ui.travelToGalaxy(galaxy) }, look];
}

export const isWayBack = ({ g: { adrift }, s: state }, { id }) =>
  id === 'ship' || (id === state.star.id && !adrift);

export const wayBackWords = ({ g: { adrift, leftShip } }, star) =>
  adrift || leftShip ? 'Back to the ship' : backWords(star);

function starActions(ui, target) {
  const { thing: star } = target;

  if (ui.g.mode === 'map') {
    const label = isWayBack(ui, star) ? wayBackWords(ui, star) : 'Fly there';

    return [{ label, run: () => ui.depart(star) }];
  }

  return canFlyTo(ui, target)
    ? [{ label: 'Fly there', run: () => ui.sailTo(star) }]
    : [{ label: 'See the whole system', run: () => ui.go(-1) }];
}

function planetActions(ui, target) {
  const { index } = target;
  const planet = ui.g.planets[index];

  if (canFlyTo(ui, target)) {
    return [{ label: 'Fly there', run: () => ui.go(index) }];
  }

  return planet.kind === 'gas'
    ? [{ label: 'See the whole system', run: () => ui.go(-1) }]
    : [{ label: 'Land here', run: () => ui.land() }];
}

const ACTIONS = { galaxy: galaxyActions, star: starActions, planet: planetActions };

export const actionsFor = (ui, target) => ACTIONS[target.kind](ui, target);
