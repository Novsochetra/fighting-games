import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { heroesOf } from '../../sim/coop/heroes.js';
import { currentZone } from '../../sim/stage/mission.js';
import { textWidth } from '../text/draw-text.js';
import { drawLoudText, loudWords } from './loud-words.js';

// a hero as wide and as tall as his banner must be clear of him
const HERO = { half: 11, tall: 34 };
// a letter this near a hero begins to fade
const NEAR = 8;

// the first of a road's rows on which no hero stands in the words, or the first of all
export function freeRow(rows, { heroes, middle = VIEW_WIDTH / 2, half, height }) {
  const isFree = (row) =>
    heroes.every(
      ({ x, y }) =>
        Math.abs(x - middle) > half + HERO.half || y < row || y - HERO.tall > row + height,
    );

  return rows.find(isFree) ?? rows[0];
}

// how much of a letter shows with the heroes where they are: none on one of them
export function letterShare({ x, row, height }, heroes) {
  const gaps = heroes.map((hero) => {
    const aside = Math.max(0, Math.abs(hero.x - x) - HERO.half);
    const over = Math.max(0, row - hero.y, hero.y - HERO.tall - row - height);

    return Math.hypot(aside, over);
  });

  return clamp(Math.min(...gaps) / NEAR, 0, 1);
}

const onScreen = (game) => heroesOf(game).map(({ x, y }) => ({ x: x - game.camera.x, y }));

const SCALE = 3;

const middleOf = (game) => currentZone(game)?.nameX ?? VIEW_WIDTH / 2;

const isZoneName = (game) => Boolean(loudWords(game).nameRows) && !game.banner.sub;

// what a zone's name takes of the sky while it is there: what else is written keeps off it
export function nameBox(game) {
  const { banner } = game;
  if (!banner || banner.stamp || banner.low || !isZoneName(game) || banner.row === undefined) {
    return null;
  }

  const width = textWidth(banner.text, SCALE);

  return {
    left: Math.round(middleOf(game) - width / 2),
    top: banner.row,
    width,
    height: 5 * SCALE,
  };
}

// a zone's name in letters that give way to a hero who jumps into them, on the row that is free as it comes
export function drawZoneName(painter, game, { rows, slide }) {
  const { banner } = game;
  const heroes = onScreen(game);
  const width = textWidth(banner.text, SCALE);
  const height = 5 * SCALE;
  const middle = middleOf(game);
  banner.row ??= freeRow(rows, { heroes, middle, half: width / 2, height });

  const left = Math.round(middle + slide - width / 2);
  [...banner.text].forEach((letter, i) => {
    const x = left + i * 4 * SCALE;
    const share = letterShare({ x: x + SCALE, row: banner.row, height }, heroes);
    if (letter !== ' ' && share > 0) {
      painter.alpha(share);
      drawLoudText(painter, letter, { x, y: banner.row, scale: SCALE, color: banner.color });
    }
  });
  painter.alpha(1);
}
