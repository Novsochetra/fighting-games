import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { mixColors } from '../../../lib/color.js';
import { shareOver } from '../../../lib/math.js';
import { drawLamp } from './lamp-light.js';
import { drawPool } from './light-pools.js';
import { bakedOnce } from './sun-pictures.js';

// the sky's tone gives way to the ground's between these rows, a step at a time
const TURN = [56, 152];
const STEP = 6;
const PEOPLE = 36;
const CHEST = 18;
// how far the shade gives way to a lamp's own colour in the middle of its pool
const TINT = 0.85;

// what the light leaves of each colour, row by row: white leaves it as it was painted
function bakeTone(eclipse, { high, low }) {
  const canvas = eclipse.createCanvas(VIEW_WIDTH, VIEW_HEIGHT);
  const context = canvas.getContext('2d');

  const [from, to] = TURN;
  context.fillStyle = high;
  context.fillRect(0, 0, VIEW_WIDTH, from);
  for (let y = from; y < to; y += STEP) {
    context.fillStyle = mixColors(high, low, shareOver(TURN, y + STEP / 2));
    context.fillRect(0, y, VIEW_WIDTH, STEP);
  }

  context.fillStyle = low;
  context.fillRect(0, to, VIEW_WIDTH, VIEW_HEIGHT - to);

  return canvas;
}

const tonePicture = (eclipse, light) =>
  bakedOnce(eclipse, 'tone', {
    key: `${light.high}${light.low}`,
    make: () => bakeTone(eclipse, light),
  });

export function layLightMap(eclipse, { light, sun, lamps, people, colors }) {
  const map = eclipse.map;
  const context = map.getContext('2d');
  context.globalCompositeOperation = 'source-over';
  context.globalAlpha = 1;
  context.drawImage(tonePicture(eclipse, light), 0, 0);

  const clear = { fall: 'air', color: colors.clear, alpha: light.hole };
  drawPool(context, eclipse, { ...sun, ...clear, radius: Math.round(light.reach / 4) * 4 });

  for (const { x, y } of people) {
    const kept = { fall: 'air', color: colors.people, alpha: light.people };
    drawPool(context, eclipse, { x, y: y - CHEST, ...kept, radius: PEOPLE });
  }

  for (const { lamp, strength } of lamps) {
    const alpha = strength * light.lamps * TINT;
    drawLamp(context, eclipse, { lamp, color: colors.lamps[lamp.color].tint, alpha, people });
  }

  context.globalAlpha = 1;

  return map;
}
