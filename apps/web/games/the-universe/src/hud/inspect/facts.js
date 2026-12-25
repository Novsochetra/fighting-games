import { ZONE_NAMES, systemOf } from '../../sim/galaxy.js';
import { isOutInSpace } from '../../view/out-in-space.js';
import { visitWords } from '../star-words.js';
import { galaxyInfo } from './galaxy-info.js';
import { planetInfo } from './planet-info.js';
import { starInfo } from './star-info.js';

const nowOf = (ui) => ui.g.T + ui.off;

function aboutGalaxy(ui, { thing: galaxy }) {
  const { chart, voyage } = ui.g;

  return galaxyInfo(galaxy, chart.stateOf(galaxy), {
    now: nowOf(ui),
    distance: voyage.isIn(galaxy) ? 0 : voyage.farAway(galaxy),
  });
}

function aboutStar(ui, { thing: star }) {
  const { g: game, s: state } = ui;
  const isHere = star.id === state.star.id && !isOutInSpace(game);
  const visit = visitWords(star, { isHere, visit: state.systems[star.id] });
  const zone = ZONE_NAMES[star.zone];
  const isSameGalaxy = star.g === game.voyage.gal.key;

  return starInfo(star, {
    system: systemOf(star) ?? state.home,
    now: nowOf(ui),
    story: zone ? `${visit}. It shines in ${zone}.` : `${visit}.`,
    distance: isHere || !isSameGalaxy ? 0 : game.voyage.away(star),
  });
}

function aboutPlanet(ui, { index }) {
  const { planets } = ui.g;
  const planet = planets[index];

  return planetInfo(planet, {
    host: planets[planet.host],
    moons: planets.filter(({ host }) => host === index).length,
  });
}

const ABOUT = { galaxy: aboutGalaxy, star: aboutStar, planet: aboutPlanet };

export const factsOf = (ui, target) => ABOUT[target.kind](ui, target);
