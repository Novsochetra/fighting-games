import { dotOf, GALAXY_DOT } from '../art/star-dots.js';
import { leftover, SHAPES, starState } from '../sim/galaxy.js';
import { isAlone } from '../sim/star-fate.js';
import { farWords } from './measures.js';
import { newbornWords } from './star-words.js';

const MOST = 8;
const OUT_OF_THE_GALAXY = 1.15;

const byDistance = (one, other) => one.distance - other.distance;

function starWords({ star, distance }, now) {
  const state = starState(star, now);

  const words = {
    forming: 'Still forming',
    dead: leftover(star),
    new: newbornWords(star),
  };

  return words[state] ?? farWords(distance);
}

function starRow({ q: star, d: distance }, now) {
  return {
    key: star.id,
    thing: star,
    name: star.name,
    words: starWords({ star, distance }, now),
    color: dotOf(star.kind),
    hasPlanets: starState(star, now) !== 'dead' && !isAlone(star),
  };
}

function galaxyRow({ galaxy }) {
  return {
    key: galaxy.key,
    thing: galaxy,
    name: galaxy.name,
    words: SHAPES[galaxy.type],
    color: GALAXY_DOT,
    hasPlanets: false,
  };
}

function galaxiesNear({ chart, voyage }, now) {
  const others = chart.galaxies
    .filter(({ born, key }) => born <= now && key !== voyage.gal.key)
    .map((galaxy) => ({ galaxy, distance: voyage.farAway(galaxy) }))
    .sort(byDistance);

  return [{ galaxy: voyage.gal }, ...others].slice(0, MOST);
}

export function nearList({ g: game, off }) {
  const now = game.T + off;
  const { voyage } = game;

  if (game.mode === 'deep' && voyage.ratio > OUT_OF_THE_GALAXY) {
    return galaxiesNear(game, now).map(galaxyRow);
  }

  const near = voyage.around();
  const isForming = ({ q: star }) => starState(star, now) === 'forming';
  const shiningFirst = [...near.filter((each) => !isForming(each)), ...near.filter(isForming)];

  return shiningFirst.slice(0, MOST).map((each) => starRow(each, now));
}
