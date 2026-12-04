import { VIEW_WIDTH } from '../../../config.js';
import { trait } from './motion.js';

const SPEED = 3;
const PUFFS = 10;
const SPACING = 12;
const TALLEST = 22;
const LEAVES = 4;
const STREAKS = 42;

// where the wind is in its beat, by the clock the sim blows it by (sim/stage/wind.js): the warning
// with how far through it is, the gust, or calm
function beatOf({ period, warn, gust }, tick) {
  const beat = tick % period;
  const gustAt = period - gust;
  if (beat >= gustAt) {
    return { phase: 'gusting', age: beat - gustAt };
  }

  return beat >= gustAt - warn
    ? { phase: 'warning', age: beat - gustAt + warn }
    : { phase: 'calm' };
}

// the walk line under a spot on the screen, from the effect's own table of the road's rows by
// offset in the zone ([offset, row], the last at or before the spot)
function roadAt(effect, x, cameraX) {
  const offset = x + cameraX;
  let row = effect.road[0][1];
  for (const [from, at] of effect.road) {
    if (offset >= from) {
      row = at;
    }
  }

  return row;
}

function toneOf(dy, radius, colors) {
  if (dy > radius / 3) {
    return colors.shadow;
  }

  return dy < -radius / 3 ? colors.lit : colors.body;
}

// one round puff, row by row: its shadow below, its body, its lit top right, the outer two pixels
// of it dithered away
function drawPuff(painter, { x, y, radius, colors }) {
  for (let dy = -radius; dy <= radius; dy++) {
    const half = Math.floor(Math.sqrt(radius * radius - dy * dy));
    const tone = toneOf(dy, radius, colors);
    for (let dx = -half; dx <= half; dx++) {
      const rim = half - Math.abs(dx) < 2 || radius - Math.abs(dy) < 2;
      const lit = dx > radius / 3 && dy < 0;
      if (!rim || (x + dx + y + dy) % 2 === 0) {
        painter.use(lit ? colors.lit : tone).rect(x + dx, y + dy, 1, 1);
      }
    }
  }
}

// a wall of dust rolling in along the road from the left ahead of the push: overlapping puffs
// sitting on the walk line, the tallest at its head, each rolling a little as it goes, a few
// leaves thrown on ahead of it
function drawDustWall(painter, { effect, tick, age, cameraX, colors }) {
  const head = Math.round(age * SPEED);
  for (let puff = PUFFS - 1; puff >= 0; puff--) {
    const radius = Math.round(6 + 4 * (1 - puff / PUFFS));
    const roll = Math.sin(tick * 0.25 + puff * 1.7) * 2;
    const x = Math.round(head - puff * SPACING + roll);
    const tall = TALLEST * (1 - puff / (PUFFS + 2));
    if (x + radius > 0 && x - radius < VIEW_WIDTH) {
      const y = Math.round(
        roadAt(effect, x, cameraX) - tall + radius + Math.cos(tick * 0.25 + puff),
      );
      drawPuff(painter, { x, y, radius, colors });
    }
  }

  for (let leaf = 0; leaf < LEAVES; leaf++) {
    const x = head + 8 + Math.round(trait(leaf + 700, 0) * 30 + age * 0.5);
    const y = roadAt(effect, x, cameraX) - 10 - Math.round(trait(leaf + 700, 1) * 16);
    painter.use(colors.leaf).rect(x, y + Math.round(Math.sin(tick * 0.4 + leaf) * 2), 2, 1);
  }
}

// while the warning runs and the gust blows, the wind's streaks come thick across the whole
// screen, two pixels deep, all going right
function drawStreaks(painter, { tick, colors, strength }) {
  for (let i = 0; i < STREAKS; i++) {
    const speed = 5 + trait(i + 300, 1) * 4;
    const length = 10 + Math.round(trait(i + 300, 2) * 14);
    const x = Math.round(
      ((trait(i + 300, 0) * VIEW_WIDTH * 2 + tick * speed) % (VIEW_WIDTH + 60)) - 30,
    );
    const y = Math.round(20 + trait(i + 300, 3) * 170);
    painter
      .use(colors.head)
      .alpha(0.8 * strength)
      .rect(x + length - 5, y, 5, 2);
    painter
      .use(colors.tail)
      .alpha(0.5 * strength)
      .rect(x, y, length - 5, 2);
  }

  painter.alpha(1);
}

// the wind's cue and its push together: a wall of dust rolled in along the road during the
// warning, and streaks that thicken through the warning into the gust
export function drawWindCurl(painter, { effect, tick, cameraX, colors }) {
  const { phase, age } = beatOf(effect, tick);
  if (phase === 'calm') {
    return;
  }

  if (phase === 'warning') {
    const [shadow, body, lit, , , leaf] = colors.windCurl;
    const dust = { shadow, body, lit, leaf };
    drawDustWall(painter, { effect, tick, age, cameraX, colors: dust });
  }

  const [, , , head, tail] = colors.windCurl;
  const strength = phase === 'warning' ? age / effect.warn : 1;
  drawStreaks(painter, { tick, colors: { head, tail }, strength });
}
