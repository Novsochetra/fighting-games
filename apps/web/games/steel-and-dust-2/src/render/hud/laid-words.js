import { VIEW_WIDTH } from '../../config.js';
import { textWidth } from '../text/draw-text.js';
import { heightOf, RISES, scaleOf } from '../fx/floaters.js';
import { freeSpot, heldInView, isFree } from './word-spots.js';

// a number that is thrown drifts for this long
const DRIFTS = 20;
// two of one word this near are one word said again
const SAME_SPOT = { x: 40, y: 24 };
const LETTER = 5;

// how far from its own place each stands, and whether it still rises to it
const places = new WeakMap();

const isWord = ({ text }) => /[a-z]/i.test(text);

const saysItAgain = (floater, later) =>
  later.text === floater.text &&
  Math.abs(later.x - floater.x) < SAME_SPOT.x &&
  Math.abs(later.y - floater.y) < SAME_SPOT.y;

// a word said again on its spot takes the place of the one before, or the two are written through each other;
// and a boss's call has a plate of its own (boss-call.js)
export const wordsShown = (floaters) =>
  floaters.filter(
    (floater, i) =>
      !floater.lasts &&
      !(isWord(floater) && floaters.slice(i + 1).some((later) => saysItAgain(floater, later))),
  );

// what befalls somebody further off the picture than this is not told at its edge
const NEWS_FROM = 40;

const isNews = ({ x }, cameraX) => x > cameraX - NEWS_FROM && x < cameraX + VIEW_WIDTH + NEWS_FROM;

function boxOf(floater, cameraX) {
  const scale = scaleOf(floater);
  const width = textWidth(floater.text, scale);
  const left = Math.round(floater.x - cameraX) - Math.floor(width / 2);

  return { left, top: Math.round(heightOf(floater)), width, height: LETTER * scale, scale };
}

function restingBox(floater, cameraX) {
  const { x, vx = 0, time } = floater;
  const drifted = x + vx * Math.max(0, DRIFTS - time);

  return boxOf({ ...floater, x: drifted, time: RISES }, cameraX);
}

// all it passes over on its way up
function risingBox(now, rest) {
  const left = Math.min(now.left, rest.left);
  const top = Math.min(now.top, rest.top);
  const right = Math.max(now.left + now.width, rest.left + rest.width);

  return { left, top, width: right - left, height: now.top + now.height - top };
}

const away = (box, from) => ({ x: box.left - from.left, y: box.top - from.top, stands: true });

function rises(floater, { taken, cameraX, rest }) {
  const now = heldInView(boxOf(floater, cameraX));

  return isFree(risingBox(now, heldInView(rest)), taken) ? now : null;
}

// where one hangs that had to take another place: it stands there at once, as it would rise through what it makes
// room for, and moves on only if something comes to lie on it
function stands(floater, { taken, rest }, place) {
  const own = { ...rest, left: rest.left + place.x, top: rest.top + place.y };
  const held = heldInView(own);
  const spot = isFree(held, taken) ? held : freeSpot(own, taken);
  if (spot && spot !== held) {
    places.set(floater, away(spot, rest));
  }

  return spot;
}

// the first time `men` are in its way too, heroes and a boss: a number on a man's own chest hides him and is not read
function firstPlace(floater, { taken, men, cameraX, rest }) {
  const around = [...taken, ...men];
  const spot = rises(floater, { taken: around, cameraX, rest });
  if (spot) {
    places.set(floater, { x: 0, y: 0, stands: false });

    return spot;
  }

  const other = freeSpot(rest, around) ?? freeSpot(rest, taken);
  if (other) {
    places.set(floater, away(other, rest));
  }

  return other;
}

function boxFor(floater, scene) {
  const rest = restingBox(floater, scene.cameraX);
  const place = places.get(floater);
  if (!place) {
    return firstPlace(floater, { ...scene, rest });
  }

  const own = place.stands ? null : rises(floater, { ...scene, rest });

  return own ?? stands(floater, { ...scene, rest }, place);
}

// each word and number of the fight with the box it is written in, clear of all that is `taken` and of each other.
// One for which there is no room waits until there is
export function layWords(floaters, { taken, men, cameraX }) {
  const all = [...taken];
  const laid = [];
  for (const floater of wordsShown(floaters).filter((each) => isNews(each, cameraX))) {
    const box = boxFor(floater, { taken: all, men, cameraX });
    if (box) {
      all.push(box);
      laid.push({ floater, box });
    }
  }

  return laid;
}
