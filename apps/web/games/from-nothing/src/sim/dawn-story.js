import { DAWN_CAPTIONS } from '../data/dawn-captions.js';

const PLANETS_BORN = 1000;
const STORY_PACE = 30;
const PLANET_PACE = 8;

export const captionsFor = ({ isFirstStar }) =>
  isFirstStar ? DAWN_CAPTIONS : DAWN_CAPTIONS.filter(({ first }) => !first);

export const captionsBetween = (captions, from, to) =>
  captions.filter(({ time }) => from < time && to >= time);

export const captionAt = (captions, moment) => captions.find(({ time }) => time === moment);

// the recorded lines fit the first star's story at the pace it sets, and no other
export const isSpoken = ({ isFirstStar, speed, storySpeed }) => isFirstStar && speed === storySpeed;

export const eraAt = (captions, now) =>
  captions.findLast(({ time }) => time <= now)?.era ?? 'The big bang';

export function startingPace(time) {
  const speed = time < PLANETS_BORN ? STORY_PACE : PLANET_PACE;

  return { speed, storySpeed: speed };
}

// The story sets the pace only while time still runs at the pace the story gave it, so a player who
// has picked their own keeps it.
export function paceAfter({ speed: captionSpeed }, { speed, storySpeed }) {
  if (!captionSpeed || speed !== storySpeed) {
    return { speed, storySpeed };
  }

  return { speed: captionSpeed, storySpeed: captionSpeed };
}

const WATCHING = ['cosmic', 'orbit'];

// on a planet, in the ship or on the map the player is busy with something else
export const isWatching = (mode) => WATCHING.includes(mode);
