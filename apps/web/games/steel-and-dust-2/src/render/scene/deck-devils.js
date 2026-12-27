import { DECK_DEVIL } from '../../data/deck-devils.js';
import { FX_SPRITES, WORLD_SIZE } from '../../data/fx-sprites.js';
import { isWet } from '../../sim/hazards/boat-motion.js';
import { waterAt } from '../../sim/stage/terrain.js';
import { drawFxFrame } from '../fx/fx-sheets.js';

const [COLUMN_STRIP, SKIRT_STRIP] = ['bedDevil', 'bedDevilNear'];
// half the width of its column where the deck cuts it
const COLUMN = 14;
const [RISES, TURNS, GOES] = [8, 8, 8];
// so far behind the boat it draws nobody any more: there it blows itself out, each of its last frames over so many px of its
// way, and no half of a column hangs on at the edge of the screen
const THINS = 6;
const past = ({ x, boat }) =>
  boat ? Math.ceil((boat.x - x - DECK_DEVIL.pullReach) / THINS) : -Infinity;

// the strip's frames: the first raise it, the next turn it once, the last let it go
export function devilFrame(devil) {
  const { time, spent } = devil;
  if (spent !== null) {
    const step = Math.floor((time - spent) / (DECK_DEVIL.grow / GOES));

    return RISES + TURNS + Math.min(GOES - 1, step);
  }

  if (past(devil) > 0) {
    return RISES + TURNS + Math.min(GOES, past(devil)) - 1;
  }

  return time < DECK_DEVIL.grow
    ? Math.floor(time / (DECK_DEVIL.grow / RISES))
    : RISES + (Math.floor((time - DECK_DEVIL.grow) / FX_SPRITES[COLUMN_STRIP].ticks) % TURNS);
}

const isStanding = (devil) => devilFrame(devil) < RISES + TURNS;

function skirtFrame({ time }) {
  const { frames, ticks } = FX_SPRITES[SKIRT_STRIP];

  return Math.floor(time / ticks) % frames;
}

// one it goes over stands in its dust, on which no shadow lies
export const isInDevil = ({ lakeRaid }, { x }) =>
  Boolean(lakeRaid?.devils?.some((devil) => Math.abs(devil.x - x) < COLUMN));

function drawStrip(painter, { game, sheets }, { name, devils, frameOf }) {
  for (const devil of devils) {
    drawFxFrame(painter, sheets, {
      ...{ name, scale: WORLD_SIZE, frame: frameOf(devil), x: devil.x },
      y: waterAt(game.terrain, devil.x)?.level ?? devil.y,
    });
  }
}

// it goes by behind the beast, his carts and all who ride: before them it would hide the fight on the deck
export function drawDeckDevils(painter, { game, sheets }) {
  const devils = (game.lakeRaid?.devils ?? []).filter((devil) => past(devil) <= GOES);
  drawStrip(painter, { game, sheets }, { name: COLUMN_STRIP, devils, frameOf: devilFrame });
}

// only the dust it drags along the ground goes before their feet. Over a pool it stirs the water instead
// (wading/devil-rings.js)
export function drawDevilSkirts(painter, { game, sheets }) {
  const boats = game.boats ?? [];
  const dry = (devil) => !boats.some((boat) => isWet(boat, devil.x));
  const devils = (game.lakeRaid?.devils ?? []).filter((devil) => dry(devil) && isStanding(devil));
  drawStrip(painter, { game, sheets }, { name: SKIRT_STRIP, devils, frameOf: skirtFrame });
}
