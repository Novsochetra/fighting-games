import { starState } from '../../sim/galaxy.js';
import { widthOf } from '../../view/galaxy-looks.js';

const BIRTH = 1000;
const STAR_RADIUS = 14;
const LEAST_RADIUS = 12;
const MOST_OF_SCREEN = 0.42;
const DISK_SHARE = 0.72;
const NEAREST_STARS = 160;
const OUT_OF_THE_GALAXY = 1.15;
const LOW = 0.5;
const STARS_FIRST = 12;

const nowOf = (ui) => ui.g.T + ui.off;
const pointOf = (game, { x, y, z }) => game.chart.center.clone().set(x, y, z);

export const galaxyTarget = (galaxy) => ({
  kind: 'galaxy',
  key: galaxy.key,
  name: galaxy.name,
  thing: galaxy,
});
export const starTarget = (star) => ({ kind: 'star', key: star.id, name: star.name, thing: star });
export const planetTarget = (planet, star) => ({
  kind: 'planet',
  key: `${star.id} ${planet.i}`,
  name: planet.name,
  index: planet.i,
});

function thingsOnMap(ui) {
  const { chart } = ui.g;
  const now = nowOf(ui);

  if (chart.level === 'universe') {
    return chart.galaxies.filter(({ born }) => born <= now).map(galaxyTarget);
  }

  if (chart.level === 'stars') {
    return chart.stars.filter((star) => starState(star, now) !== 'unborn').map(starTarget);
  }

  return [];
}

function thingsAround(ui) {
  const { g: game, s: state } = ui;
  if (!game.planets || game.T < BIRTH) {
    return [];
  }

  return [
    ...game.planets.filter(({ lost }) => !lost).map((planet) => planetTarget(planet, state.star)),
    starTarget(state.star),
  ];
}

function thingsFarAway(ui) {
  const { chart, mode, voyage } = ui.g;
  const now = nowOf(ui);
  const stars = voyage.around().slice(0, NEAREST_STARS);
  const isOutside = voyage.ratio > OUT_OF_THE_GALAXY;
  const galaxies = mode === 'deep' ? chart.galaxies : [];

  return [
    ...(isOutside ? [] : stars.map(({ q: star }) => starTarget(star))),
    ...galaxies
      .filter(({ born, key }) => born <= now && (isOutside || key !== voyage.gal.key))
      .map(galaxyTarget),
  ];
}

export function thingsInView(ui) {
  const { lowness, mode } = ui.g;

  if (mode === 'map') {
    return thingsOnMap(ui);
  }

  if (mode === 'deep') {
    return thingsFarAway(ui);
  }

  if (mode === 'ship' && lowness < LOW) {
    return [...thingsAround(ui), ...thingsFarAway(ui)];
  }

  return mode === 'orbit' || mode === 'ship' ? thingsAround(ui) : [];
}

function galaxyPlace({ g: game }, galaxy) {
  const { chart, mode, voyage } = game;
  const isOnMap = mode === 'map';
  const seen = isOnMap ? game.project(chart.gpos(galaxy)) : voyage.seeGalaxy(galaxy);
  const size = widthOf(galaxy) * chart.stateOf(galaxy).size * DISK_SHARE;

  return seen && { ...seen, size, haze: isOnMap ? seen.d * 0.3 : STARS_FIRST };
}

function starPlace({ g: game, s: state }, star) {
  const { mode, sun, voyage } = game;

  if (mode === 'map') {
    const seen = game.project(pointOf(game, star));

    return seen && { ...seen, radius: STAR_RADIUS, haze: seen.d * 0.12 };
  }

  if (star.id === state.star.id && mode !== 'deep') {
    const seen = game.screen(pointOf(game, { x: 0, y: 0, z: 0 }));

    return seen && { ...seen, size: sun?.size ?? 0 };
  }

  const seen = voyage.see(star);

  return seen && { ...seen, radius: STAR_RADIUS, haze: voyage.away(star) * 0.25 };
}

function planetPlace({ g: game }, index) {
  const planet = game.planets?.[index];
  const seen = planet && !planet.lost && game.screen(game.planetPos(planet));

  return seen && { ...seen, size: planet.radius };
}

// the edge of a ball near the eye is where the line of sight touches it, wider than its middle
const slopeOf = ({ size, d: distance }) =>
  distance > size ? size / Math.sqrt(distance ** 2 - size ** 2) : Infinity;

const PLACES = {
  galaxy: (ui, { thing }) => galaxyPlace(ui, thing),
  star: (ui, { thing }) => starPlace(ui, thing),
  planet: (ui, { index }) => planetPlace(ui, index),
};

export function placeOf(ui, target) {
  const place = PLACES[target.kind](ui, target);
  if (!place) {
    return null;
  }

  const { cam, size: screen } = ui.g;
  const pixels = screen.h / 2 / Math.tan((cam.fov * Math.PI) / 360);
  const radius = place.radius ?? Math.max(LEAST_RADIUS, pixels * slopeOf(place));
  if (radius > Math.min(screen.h, screen.w) * MOST_OF_SCREEN) {
    return null;
  }

  return { x: place.x, y: place.y, radius, haze: place.haze ?? 0 };
}
