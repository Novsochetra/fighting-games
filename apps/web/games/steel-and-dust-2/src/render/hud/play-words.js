import { COLORS } from '../../art/colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { hurtBox } from '../../sim/combat/boxes.js';
import { heroesOf } from '../../sim/coop/heroes.js';
import { drawHealthBar, showsHealth, warningAt } from '../fighters/enemy-markers.js';
import { drawTagsOver } from '../fighters/player-tags.js';
import { raiderInk } from '../fighters/world-dims.js';
import { isBlinkedOut } from '../fx/floaters.js';
import { textWidth } from '../text/draw-text.js';
import { layWords } from './laid-words.js';
import { drawLoudText, isWrittenOnScreen } from './loud-words.js';
import { platesShown } from './plates-shown.js';
import { freeSpot } from './word-spots.js';

const BAR = { width: 22, height: 5, up: 47 };
const HERO = { half: 7, tall: 40, top: 46 };
const WARNING = { raider: 2, boss: 3 };

const isIn = ({ left, width }) => left > -width && left < VIEW_WIDTH;

const barOf = (fighter, cameraX) => ({
  ...{ width: BAR.width, height: BAR.height },
  left: Math.round(fighter.x - cameraX) - BAR.width / 2,
  top: Math.round(fighter.y) - BAR.up,
});

// two raiders side by side would wear one long bar between them, and one at the picture's edge half a bar
function layBars(game, taken) {
  const bars = [];
  for (const fighter of game.fighters.filter(showsHealth)) {
    const own = barOf(fighter, game.camera.x);
    const box = isIn(own) && freeSpot(own, [...taken, ...bars.map((bar) => bar.box)]);
    if (box) {
      bars.push({ fighter, box });
    }
  }

  return bars;
}

function warningBox(fighter, cameraX) {
  const { x, y } = warningAt(fighter);
  const scale = fighter.def.boss ? WARNING.boss : WARNING.raider;
  const width = textWidth('!', scale);

  return {
    ...{ width, height: 5 * scale, scale },
    left: Math.round(x - cameraX - width / 2),
    top: Math.round(y) - 5 * (scale - 1),
  };
}

function layWarnings(game, taken) {
  return game.fighters
    .filter((fighter) => fighter.side === 'enemy' && warningAt(fighter))
    .map((fighter) => warningBox(fighter, game.camera.x))
    .filter(isIn)
    .map((box) => freeSpot(box, taken))
    .filter(Boolean);
}

const heroBox = ({ x, y }, cameraX) => ({
  ...{ width: 2 * HERO.half, height: HERO.tall },
  left: Math.round(x - cameraX) - HERO.half,
  top: Math.round(y) - HERO.top,
});

// a number over a boss's head or chest hides what he is about to do
function bossBox({ boss, camera }) {
  const body = boss && hurtBox(boss);

  return body ? [{ ...body, left: Math.round(body.x - camera.x), top: Math.round(body.y) }] : [];
}

const boxesOf = (laid) => laid.map(({ box }) => box);

// everything written over the fight, each with its place on the screen: the plates of the HUD keep theirs, the
// raiders' bars make room for those, their warnings for the bars, and the words and numbers for all of them. In an
// ultimate's black-out the raiders are only ink, with nothing over their heads
export function layPlayWords(game) {
  const plates = platesShown(game);
  const isInked = raiderInk(game) !== null;
  const bars = isInked ? [] : layBars(game, plates);
  const warnings = isInked ? [] : layWarnings(game, [...plates, ...boxesOf(bars)]);
  const words = layWords(game.floaters, {
    taken: [...plates, ...boxesOf(bars), ...warnings],
    men: [...heroesOf(game).map((hero) => heroBox(hero, game.camera.x)), ...bossBox(game)],
    cameraX: game.camera.x,
  });

  return { bars, warnings, words };
}

function drawWarning(painter, { left, top, scale }, tickCount) {
  const color = (tickCount >> 1) & 1 ? COLORS.butter : COLORS.red;
  drawLoudText(painter, '!', { x: left, y: top, color, scale });
}

// on a road whose words are `outlined` they lie on the screen itself: over whatever dust hangs before the fight,
// on whole pixels while the picture shakes and punches, and none of them on another
export function drawPlayWords(painter, game) {
  if (!isWrittenOnScreen(game) || game.mode === 'title') {
    return;
  }

  const { bars, warnings, words } = layPlayWords(game);
  bars.forEach(({ fighter, box }) => drawHealthBar(painter, fighter, box));
  warnings.forEach((box) => drawWarning(painter, box, game.tickCount));
  for (const { floater, box } of words) {
    if (!isBlinkedOut(floater)) {
      const { left: x, top: y, scale } = box;
      drawLoudText(painter, floater.text, { x, y, scale, color: floater.color });
    }
  }

  drawTagsOver(painter, game, [...boxesOf(bars), ...boxesOf(words)]);
}
