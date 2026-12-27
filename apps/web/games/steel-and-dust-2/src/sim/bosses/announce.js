import { BOSS_ULT_COLORS } from '../../art/boss-colors.js';
import { bodyPoint } from '../fighters/body-point.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText, addRing, showBanner } from '../fx/effects.js';
import { missionOf } from '../stage/mission.js';

// its chest and the air over its head, in its own units (body-point.js)
const CHEST = { ahead: 6, up: 26 };
const ABOVE_HEAD_UP = 56;
const TITLE_TICKS = 74;
// ticks its name stays up on a plate, on a road that writes it there (`outlinedWords`)
const PLATE_LASTS = 90;

function nameOverHead(game, boss, { move, color }) {
  addFloatText(game, {
    ...bodyPoint(boss, { up: move.calloutUp ?? ABOVE_HEAD_UP }),
    text: move.name,
    color,
    ...(missionOf(game).outlinedWords && { lasts: PLATE_LASTS }),
  });
}

// over its head, or, for a move with `titled`, which takes the whole screen as its stage, as large as a title
function callOut(game, boss, { move, color }) {
  const { name: text, titled } = move;

  if (titled) {
    showBanner(game, { text, color, time: TITLE_TICKS, place: titled });
  } else {
    nameOverHead(game, boss, { move, color });
  }
}

// a boss calls its ultimate by name as it gathers itself, so the player knows what is coming; a move
// that raises something over the boss (the Naga Raja's orb) calls it higher, clear of it
export function announceBossUltimate(game, boss, move) {
  const colors = BOSS_ULT_COLORS[boss.kind];
  addRing(game, { ...bodyPoint(boss, CHEST), color: colors.ring, big: true });
  callOut(game, boss, { move, color: colors.title });
  shake(game, 3, 20);
  game.io.sfx('bossUltimate', false, { x: boss.x });
}
