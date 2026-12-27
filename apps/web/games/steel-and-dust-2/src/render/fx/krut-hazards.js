import { FX_SPRITES, WORLD_SIZE, fxLength } from '../../data/fx-sprites.js';
import { FEATHER } from '../../sim/hazards/krut-feathers.js';
import { swingsOf } from '../../sim/hazards/krut-keepsake.js';
import { RAIN, isFallingNow, rainAt, rankColumns } from '../../sim/hazards/krut-rain.js';
import { drawFxFrame, fxFrameAt } from './fx-sheets.js';
import { drawKrutShadow, drawOnLevels } from './krut-shadow.js';

const STILL_FRAME = 4;
// the feather's frame that flies level: the ones before it dive, the ones after it climb
const LEVEL = 6;
// the frames of a rank's marks: the first grow, the last take turns
const [SHADE_GROWS, SAND_JUMPS] = [5, 3];
// the last feather's: one swing to the right and back, level again in its eighth frame, then lying, then with the sun on it
const [SWING, LEVELS_OUT, LYING, SUNLIT] = [16, 7, 16, 3];
const GLINTS_EVERY = 160;
// the first rank's marks: from this tick of his call on, and how far they run out from under him in each
const FIRST_RANK = { from: 40, spreads: 8 };

export function drawKrutFeather(painter, shot, sheets) {
  const { x, y, angle, direction } = shot;
  const frame = LEVEL - Math.round((angle * LEVEL) / (Math.PI / 2));
  drawFxFrame(painter, sheets, { name: 'krutFeather', frame, x, y, facing: direction });
}

function drawStuckFeather(painter, shot, sheets) {
  const shivers = Math.min(shot.time, shot.life - shot.time) < FEATHER.shivers;
  const frame = shivers ? (shot.time >> 2) % STILL_FRAME : STILL_FRAME;
  drawFxFrame(painter, sheets, { name: 'krutFeatherStuck', frame, x: shot.x, y: shot.y + 1 });
}

export function drawRainMark(painter, { x, y, time }, sheets) {
  const { ticks } = FX_SPRITES.krutRainMark;
  const grown = Math.max(0, Math.floor((time / (RAIN.warn * 0.6)) * SHADE_GROWS));
  const frame = grown < SHADE_GROWS ? grown : SHADE_GROWS + (Math.floor(time / ticks) % SAND_JUMPS);
  drawFxFrame(painter, sheets, {
    ...{ name: 'krutRainMark', frame, scale: WORLD_SIZE },
    ...{ x: Math.round(x), y },
  });
}

export function drawFirstRank(painter, { game, floorAt }, sheets) {
  const { boss } = game;
  if (boss?.move?.id !== 'krutTempest') {
    return;
  }

  const reached = (boss.moveTime - FIRST_RANK.from) * FIRST_RANK.spreads;
  rankColumns(game, 0)
    .filter((x) => Math.abs(x - boss.x) < reached)
    .forEach((x) => drawRainMark(painter, { x, y: floorAt(x), time: 0 }, sheets));
}

function drawFeatherRain(painter, shot, sheets) {
  if (isFallingNow(shot)) {
    drawKrutFeather(painter, { ...shot, y: rainAt(shot) }, sheets);
  }
}

function drawGouge(painter, { x, y, time, life }, sheets, { floorAt } = {}) {
  const frame = fxFrameAt('krutDustGouge', time - life + fxLength('krutDustGouge'));
  drawOnLevels(painter, sheets, {
    ...{ name: 'krutDustGouge', frame, x, y, down: 0 },
    floorAt: floorAt ?? (() => y),
  });
}

// facing left its picture is turned round, so it is half a swing on: the end it moves towards is the one that lifts
const swungTo = (time, direction) =>
  Math.floor(swingsOf(time) * SWING + (direction < 0 ? SWING / 2 : 0)) % SWING;

// come down with one end up, it rocks on over the floor until it is level, by the shorter way
function settlingFrame({ time, landed, direction }) {
  const from = swungTo(landed, direction);
  const left = LEVELS_OUT - from;
  const steps = Math.floor((time - landed) / FX_SPRITES.krutKeepsake.ticks);

  return steps < Math.abs(left) ? from + Math.sign(left) * steps : LYING;
}

function glintFrame({ time, landed }) {
  const step = Math.floor(((time - landed) % GLINTS_EVERY) / FX_SPRITES.krutKeepsake.ticks);
  const lit = step - Math.floor(GLINTS_EVERY / 2 / FX_SPRITES.krutKeepsake.ticks);

  return lit > 0 && lit <= SUNLIT ? LYING + lit : LYING;
}

function keepsakeFrame(feather) {
  if (!feather.lies) {
    return swungTo(feather.time, feather.direction);
  }

  const frame = settlingFrame(feather);

  return frame === LYING ? glintFrame(feather) : frame;
}

function drawKeepsake(painter, feather, sheets) {
  const { x, y, direction } = feather;
  const frame = keepsakeFrame(feather);
  drawFxFrame(painter, sheets, { name: 'krutKeepsake', frame, x, y: y + 2, facing: direction });
}

export const KRUT_HAZARD_DRAWERS = {
  krutFeather: drawKrutFeather,
  krutFeatherBack: drawKrutFeather,
  krutFeatherStuck: drawStuckFeather,
  krutRain: drawFeatherRain,
  krutShadow: drawKrutShadow,
  krutGouge: drawGouge,
  krutKeepsake: drawKeepsake,
};
