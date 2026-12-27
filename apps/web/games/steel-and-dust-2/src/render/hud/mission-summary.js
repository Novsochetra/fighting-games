import { SUMMARY_COLORS as COLORS } from '../../art/mission-summary.js';
import { LOOT_SPRITES } from '../../data/loot-sprites.js';
import {
  countDoneAt,
  rowStartsAt,
  shownValue,
  SUMMARY,
  SUMMARY_KINDS,
  summaryValues,
  TOTAL_ROW,
} from '../../data/mission-summary.js';
import { clamp, easeOutBack, easeOutCubic } from '../../lib/math.js';
import { drawLootFrame } from '../scene/loot-sheets.js';
import { drawText } from '../text/draw-text.js';
import { clearLayout } from './clear-layout.js';
import { drawPanelLabel, drawPanelRule, drawRowLabel, drawSummaryPanel } from './summary-panel.js';
import { countWidth, ICON, summaryPlaces } from './summary-places.js';

const RULE_Y = 33;
const ICON_ZOOM = 2;
const RISE = 6;
const FADE_TICKS = 4;
const WAITING = 0.3;
const FLASH_TICKS = 6;
const SPARKLE = LOOT_SPRITES.sparkle;

// a count flashes white as it lands; a kind the hero took none of stays dim
function countColor({ value, since, color }) {
  if (!value) {
    return COLORS.none;
  }

  const sinceDone = since - countDoneAt(value);

  return sinceDone >= 0 && sinceDone < FLASH_TICKS ? COLORS.flash : color;
}

// the icon turns while its count rolls up
function iconFrame(name, { value, since }) {
  const { frames, ticks } = LOOT_SPRITES[name];

  return value && since < countDoneAt(value) ? Math.floor(since / ticks) % frames : 0;
}

// each row hops up into place and fades in
function rowEntry(clearTime, row) {
  const since = clearTime - rowStartsAt(row);
  const pop = clamp(since / SUMMARY.popTicks, 0, 1);
  const lift = Math.round((1 - easeOutBack(pop)) * RISE);

  return { since, lift, alpha: clamp(since / FADE_TICKS, 0, 1) };
}

const iconOf = ({ name, frame, left, y }) => ({
  ...{ name, frame, zoom: ICON_ZOOM },
  ...{ x: left + ICON.size / 2, y: y + ICON.size - 1 },
});

// an icon and its count side by side, centered on x, or from `left` on
function drawCount(painter, sheets, { text, color, ...count }) {
  const { x, y, left = Math.round(x - countWidth(text) / 2) } = count;
  drawLootFrame(painter, sheets, iconOf({ ...count, left }));
  drawText(painter, text, {
    x: left + ICON.size + ICON.gap,
    y: y + 4,
    color,
    scale: ICON.textScale,
  });
}

// a count of the row that has not come up yet leaves its icon there, dim, or the panel would be half empty
function drawWaiting(painter, { sheets, spots }, { row, name }) {
  if (spots[row].left === undefined) {
    return;
  }

  painter.alpha(WAITING);
  drawLootFrame(painter, sheets, iconOf({ ...spots[row], name, frame: 0 }));
  painter.alpha(1);
}

function drawRow(painter, scene, { row, name, sign = '', color }) {
  const { sheets, clearTime, values, spots } = scene;
  const { since, lift, alpha } = rowEntry(clearTime, row);
  if (since < 0) {
    drawWaiting(painter, scene, { row, name });
    return;
  }

  const value = values[row];
  painter.alpha(alpha);
  drawCount(painter, sheets, {
    ...spots[row],
    name,
    y: spots[row].y + lift,
    text: `${sign}${shownValue(value, since)}`,
    color: countColor({ value, since, color }),
    frame: iconFrame(name, { value, since }),
  });
  painter.alpha(1);
}

// a sparkle flares at either side of the take as it lands
function drawTakeSparkles(painter, { sheets, spots, sparkles }, { value, since }) {
  const age = since - countDoneAt(value);
  if (!value || age < 0 || age >= SPARKLE.frames * SPARKLE.ticks) {
    return;
  }

  const frame = Math.floor(age / SPARKLE.ticks);
  const y = spots[TOTAL_ROW].y + ICON.size - 2;
  for (const side of [-1, 1]) {
    const x = spots[TOTAL_ROW].x + side * sparkles;
    drawLootFrame(painter, sheets, { name: 'sparkle', frame, x, y, zoom: ICON_ZOOM });
  }
}

function drawTake(painter, scene) {
  drawRow(painter, scene, { row: TOTAL_ROW, name: 'coin', sign: '+', color: COLORS.take });
  const { since } = rowEntry(scene.clearTime, TOTAL_ROW);
  drawTakeSparkles(painter, scene, { value: scene.values[TOTAL_ROW], since });
}

function drawPane(painter, { box: { y, ...pane }, labelAt }, opacity) {
  const rise = Math.round((1 - opacity) * RISE);
  const box = { ...pane, y: y + rise };
  drawSummaryPanel(painter, { box, opacity });
  if (labelAt) {
    drawRowLabel(painter, { text: 'Loot', x: labelAt.x, y: labelAt.y + rise, opacity });
    return;
  }

  drawPanelLabel(painter, { text: 'Loot', box, opacity });
  drawPanelRule(painter, { box, y: box.y + RULE_Y, opacity });
}

// what the hero gathered on the road, under the clear card (data/mission-summary.js times it)
export function drawMissionSummary(painter, game, view) {
  const open = (game.clearTime - SUMMARY.openAt) / SUMMARY.openTicks;
  if (!game.clearTime || open < 0) {
    return;
  }

  const opacity = easeOutCubic(Math.min(1, open));
  const values = summaryValues(game.missionLoot);
  const places = summaryPlaces(clearLayout(game).summary, values);
  drawPane(painter, places, opacity);
  const scene = { sheets: view.lootSheets, clearTime: game.clearTime, values, ...places };
  SUMMARY_KINDS.forEach((name, row) =>
    drawRow(painter, scene, { row, name, color: COLORS.count[name] }),
  );
  drawTake(painter, scene);
}
