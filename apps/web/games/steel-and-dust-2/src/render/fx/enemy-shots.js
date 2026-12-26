import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { BLAZE_OUT } from '../../sim/hazards/blazes.js';
import { SHOT_RULES } from '../../sim/hazards/shot-rules.js';
import { point } from '../painter.js';
import { drawBlaze } from './forge-hazards.js';
import { drawFxFrame } from './fx-sheets.js';
import { drawPatchFire } from './patch-fire.js';

export function drawBolt(painter, bolt) {
  const back = point(bolt.x - bolt.direction * 7, bolt.y);
  const tip = point(bolt.x + bolt.direction * 5, bolt.y);
  painter.use(COLORS.outline).line(back, tip, 3);
  painter.use(FX_COLORS.boltShaft).line(back, tip, 1);
  painter.use(bolt.color).rect(tip.x - (bolt.direction > 0 ? 2 : 0), bolt.y - 1, 2, 2);
  painter.use(FX_COLORS.boltFletch).rect(back.x - 1, bolt.y - 2, 2, 1);
  painter.use(FX_COLORS.boltFletch).rect(back.x - 1, bolt.y + 1, 2, 1);
}

// a spinning knot of glowing sand that thins out at the end of its flight
export function drawSand(painter, sand) {
  painter.alpha(sand.time > 52 ? (64 - sand.time) / 12 : 0.9);
  for (let i = 0; i < 14; i++) {
    const angle = sand.time * 0.35 + i * 0.9;
    const radius = 4 + (i % 4) * 2.5;
    const x = sand.x + Math.cos(angle) * radius * 0.7;
    const y = sand.y + Math.sin(angle) * radius;
    painter.use(i % 3 ? FX_COLORS.mirage : FX_COLORS.mirageLight).rect(x - 1, y - 1, 2, 2);
  }

  painter.alpha(1);
}

export function drawVenom(painter, venom) {
  const x = Math.round(venom.x);
  const y = Math.round(venom.y);
  painter.use(FX_COLORS.venomDark).rect(x - 3, y - 2, 6, 5);
  painter.use(FX_COLORS.venom).rect(x - 2, y - 2, 4, 4);
  painter.use(FX_COLORS.venomLight).rect(x - 1 + venom.direction, y - 2, 1, 1);
  painter.use(FX_COLORS.venom).rect(x - venom.direction * 4, y, 2, 1);
}

function drawRoadPot(painter, { x, y, time, direction }, sheets) {
  const { frames, ticks } = FX_SPRITES.pkPot;
  const frame = Math.floor(time / ticks) % frames;
  drawFxFrame(painter, sheets, { name: 'pkPot', frame, x, y, facing: direction });
}

export function drawBomb(painter, bomb, sheets) {
  if (bomb.look) {
    drawRoadPot(painter, bomb, sheets);
    return;
  }

  const x = Math.round(bomb.x);
  const y = Math.round(bomb.y);
  painter.use(COLORS.outline).rect(x - 3, y - 3, 7, 7);
  painter.use(FX_COLORS.potClay).rect(x - 2, y - 2, 5, 5);
  painter.use(FX_COLORS.potDark).rect(x - 2, y + 1, 5, 1);
  painter.use(COLORS.cream).rect(x - 1, y - 2, 1, 1);
  painter.use((bomb.time >> 1) & 1 ? COLORS.gold : COLORS.white).rect(x, y - 5, 1, 2);
}

const POT_FIRE_LIFE = SHOT_RULES.fire.range - BLAZE_OUT;

export function drawFire(painter, fire, sheets, road) {
  if (fire.look) {
    drawPatchFire(painter, fire, sheets, road);
    return;
  }

  drawBlaze(painter, { ...fire, life: POT_FIRE_LIFE }, sheets);
}
