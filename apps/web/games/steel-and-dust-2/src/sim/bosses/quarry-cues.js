import { COLORS } from '../../art/colors.js';
import { bodyPoint, bodySize } from '../fighters/body-point.js';
import { addDust, addSparks } from '../fx/particles.js';
import { addBurst } from '../summons/bursts.js';

function scrape(game, fighter, move, time) {
  const [, ahead] = move.scrapes.find(([at]) => at === time);
  const at = bodyPoint(fighter, { ahead, up: 1 });
  addSparks(game, { ...at, count: 7, color: COLORS.gold, speed: 2.2 });
  addDust(game, { ...at, count: 2, color: COLORS.smoke });
  game.io.sfx('armor', false, { x: at.x, vol: 0.35 });
}

function glintOnSaw(game, fighter, move) {
  const at = bodyPoint(fighter, move.sawGlint);
  addBurst(game, { sprite: 'glint', ...at, scale: bodySize(fighter, 1) });
  game.io.sfx('warn', false, { x: at.x, vol: 0.5 });
}

function skid(game, fighter) {
  const at = bodyPoint(fighter, { ahead: -6, up: 0 });
  addDust(game, { ...at, count: 5, color: COLORS.smoke });
}

export const QUARRY_CUES = [
  [(move, time) => Boolean(move.scrapes?.some(([at]) => at === time)), scrape],
  [(move, time) => time === move.sawGlint?.at, glintOnSaw],
  [(move, time) => Boolean(move.skids?.includes(time)), skid],
];
