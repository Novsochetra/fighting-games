import { HERO_THEMES } from '../../art/hero-themes.js';
import { heroById } from '../../data/heroes.js';
import { shareOver } from '../../lib/math.js';
import { heroIdOf } from '../../sim/coop/heroes.js';
import { shownInDoorway } from './doorway.js';
import { loudWords } from '../hud/loud-words.js';

// over a hero's head, in their own pixels
const TAG_HEIGHT = 54;
// two heroes nearer than this would wear their tags on top of each other
const NEAR = 24;
const TAG_ROW = 7;
// over a word, their dark edges and a little of the picture between them
const OVER_WORD = 11;
const TAG_HALF = 5;
const RAIDER_HALF = 8;
const CLOSE = [8, 22];

// how much higher the second player's tag goes, so that it stands over the first's
export function tagLift([one, other]) {
  const apart = other.y - one.y;
  const isOver = Math.abs(other.x - one.x) < NEAR && Math.abs(apart) < TAG_ROW;

  return isOver ? TAG_ROW + apart : 0;
}

const meets = ({ x, y }, { left, top, width, height }) =>
  x + TAG_HALF > left && x - TAG_HALF < left + width && y < top + height + 1 && y + 5 > top;

// a tag that would lie on a word stands over it: a guard that breaks is news, and the tag is not
export function clearOfWords({ x, y }, boxes) {
  const upwards = [...boxes].sort((one, other) => other.top - one.top);

  return upwards.reduce((row, box) => (meets({ x, y: row }, box) ? box.top - OVER_WORD : row), y);
}

// how much of a tag shows while raiders or a boss stand beside its hero, so many pixels from his body: in the thick of
// a fight it lies on their heads, and his Shade tells him apart
export function tagShare(game, hero) {
  const gaps = game.fighters
    .filter(
      ({ side, state, y }) =>
        side === 'enemy' && state !== 'ko' && Math.abs(y - hero.y) < TAG_HEIGHT,
    )
    .map(({ x, def }) => Math.abs(x - hero.x) - (def.halfWidth ?? RAIDER_HALF));

  return shareOver(CLOSE, Math.min(...gaps, CLOSE[1]));
}

function tagsOf(game) {
  const { player, partner } = game;
  if (!partner || game.mode === 'title') {
    return [];
  }

  const { outlined } = loudWords(game);
  const lift = outlined && !player.away ? tagLift([player, partner]) : 0;

  return [
    { text: 'P1', hero: player, lift: 0 },
    { text: 'P2', hero: partner, lift },
  ]
    .filter(({ hero }) => !hero.away)
    .map(({ text, hero, lift: over }) => ({
      ...{ text, hero, x: hero.x, y: hero.y - TAG_HEIGHT - over },
      color: HERO_THEMES[heroById(heroIdOf(game, hero)).id].spark,
    }));
}

// in a run for two each hero carries P1 or P2 over their head in their Shade's spark, so two
// players tell their heroes apart at a glance, even playing the same Shade
export function drawPlayerTags(painter, game) {
  const { draw } = loudWords(game);
  for (const { text, x, y, color } of tagsOf(game)) {
    draw(painter, text, { x, y, color, align: 'center' });
  }
}

// the same on the screen itself, over whatever words are there; a tag fades with its hero in a doorway
export function drawTagsOver(painter, game, boxes) {
  const { draw } = loudWords(game);
  for (const { text, hero, color, ...at } of tagsOf(game)) {
    const x = Math.round(at.x - game.camera.x);
    painter.alpha(shownInDoorway(game, hero) * tagShare(game, hero));
    draw(painter, text, { x, y: clearOfWords({ x, y: at.y }, boxes), color, align: 'center' });
    painter.alpha(1);
  }
}
