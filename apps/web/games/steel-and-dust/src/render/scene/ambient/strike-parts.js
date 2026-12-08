import { drawFx } from './fx-sprite.js';
import { fillClipped, trait } from './motion.js';

const JAG = 9;
// the arcs jump on the mast's top this many pixels, in the hum's last ARC_TICKS ticks
const ARC_REACH = 20;
const ARC_TICKS = 30;
const SPARKS = 7;
const SPARK_GRAVITY = 0.12;

// the orb on the tip grows from 6 to 18 pixels as it hums, flickering, laid on so it shows on pale
// cloud as well as dark; a blue halo round a white core where the painted orb is missing
export function drawHum(painter, { x, y, share, age, sprites, colors: [core, halo] }) {
  const flicker = 0.65 + 0.35 * Math.abs(Math.sin(age * 0.9) * Math.sin(age * 0.37 + 1));
  const size = Math.round(6 + share * 12);
  const box = { x: x - size / 2, y: y - size / 2, width: size, height: size, alpha: flicker };
  box.blend = 'source-over';
  if (drawFx(painter, sprites, 'fx-orb', box)) {
    return;
  }

  painter.use(halo).alpha(0.3 + share * 0.4);
  const half = size >> 1;
  fillClipped(painter, { x: x - half, y: y - half, width: size + 1, height: size + 1 });
  painter.use(core).alpha(flicker);
  fillClipped(painter, { x: x - 1, y: y - 1, width: 3, height: 3 });
}

// two or three small arcs jump about the mast's top in the hum's last ticks, by turns either side
// of it, a new spot every three ticks, edged dark like the bolt
export function drawArcs(painter, { x, y, left, age, sprites }) {
  if (left > ARC_TICKS) {
    return;
  }

  const jump = Math.floor(age / 3);
  const count = 2 + Math.floor(trait(jump, 4) * 2);
  for (let i = 0; i < count; i++) {
    const seed = jump * 7 + i;
    const side = i % 2 ? 3 : -11;
    const spot = {
      x: x + side + Math.round(trait(seed, 5) * 4),
      y: y + 4 + Math.round(trait(seed, 6) * (ARC_REACH - 4)),
    };
    const name = trait(seed, 7) < 0.5 ? 'fx-arc-a' : 'fx-arc-b';
    const look = { flip: trait(seed, 8) < 0.5, blend: 'source-over', edge: 0.5 };
    drawFx(painter, sprites, name, { ...spot, ...look });
  }
}

function zigzag(painter, { x, y, seed, width }) {
  let left = x + Math.round((trait(seed, 2) - 0.5) * 40);
  const half = width >> 1;
  for (let top = 0; top < y; top += JAG) {
    const toward = Math.round((x - left) * (JAG / Math.max(y - top, JAG)));
    const step = toward + Math.round((trait(seed + top, 3) - 0.5) * 8);
    const height = Math.min(JAG, y - top);
    const across = { x: Math.min(left, left + step) - half, y: top, height: width };
    fillClipped(painter, { ...across, width: Math.abs(step) + width });
    fillClipped(painter, { x: left + step - half, y: top, width, height });
    left += step;
  }
}

// the painted bolt from the top of the screen down to the tip, laid on over a dark edge so it reads
// against pale cloud, then added again for its glow: the two bolts by turns, each mirrored every other time, so
// no two strikes in a row look alike; a drawn zigzag without them
export function drawBolt(painter, { x, y, seed, sprites, colors: [core, halo] }) {
  const name = seed % 2 ? 'fx-bolt-b' : 'fx-bolt-a';
  const width = sprites?.[name]?.image.width ?? 0;
  const box = { x: x - (width >> 1), y: 0, height: y, flip: Math.floor(seed / 2) % 2 === 1 };
  if (drawFx(painter, sprites, name, { ...box, blend: 'source-over', edge: 0.5 })) {
    drawFx(painter, sprites, name, { ...box, alpha: 0.6 });

    return;
  }

  painter.use(halo).alpha(0.6);
  zigzag(painter, { x, y, seed, width: 3 });
  painter.use(core).alpha(0.95);
  zigzag(painter, { x, y, seed, width: 1 });
}

export function drawSparks(painter, { x, y, seed, age, life, color }) {
  painter.use(color);
  for (let i = 0; i < SPARKS; i++) {
    const speedX = (trait(seed * 13 + i, 9) - 0.5) * 1.8;
    const speedY = -0.6 - trait(seed * 13 + i, 10) * 0.9;
    const sparkX = x + speedX * age;
    const sparkY = y + speedY * age + (SPARK_GRAVITY * age * age) / 2;
    painter.alpha(1 - age / life);
    fillClipped(painter, { x: Math.round(sparkX), y: Math.round(sparkY), width: 1, height: 1 });
  }
}

// light crawls down a chain from the beam to what hangs on it (`crawl`: its x and its rows)
export function drawCrawl(painter, { crawl, x, share, sprites }) {
  const height = crawl.to - crawl.from;
  const box = { x: x - 7, y: crawl.from, width: 14, height, shown: share, alpha: 1 - share / 2 };
  drawFx(painter, sprites, 'fx-crawl', box);
}
