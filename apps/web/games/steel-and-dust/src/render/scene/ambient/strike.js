import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';
import { trait } from './motion.js';
import { drawArcs, drawBolt, drawCrawl, drawHum, drawSparks } from './strike-parts.js';

const SALT = 27000;
// a strike's life in ticks after the hum: the bolt, the orb left on the tip, the crawl down the
// chain, and the sparks falling longest
const BOLT = 5;
const ORB = 8;
const CRAWL = 8;
const LIFE = 18;
// the white over the whole screen as the bolt falls: [ticks, alpha]
const FLASH = [
  [2, 0.3],
  [5, 0.12],
];

// where in each period the bolt falls: the hum before it, then the strike, the same moment however
// many frames are drawn
export function strikePhase(effect, tick) {
  const period = Math.floor(tick / effect.period);
  const room = effect.period - effect.hum - LIFE;
  const start = Math.floor(trait(period + SALT, 1) * Math.max(room, 1));
  const age = tick - period * effect.period - start;

  if (age < 0 || age >= effect.hum + LIFE) {
    return null;
  }

  return age < effect.hum
    ? { hum: age / effect.hum, age, left: effect.hum - age }
    : { bolt: age - effect.hum, seed: period };
}

function drawFlash(painter, { age, color }) {
  const flash = FLASH.find(([until]) => age < until);
  if (flash) {
    painter.use(color).alpha(flash[1]);
    painter.rect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  }
}

function drawFall(painter, { effect, phase, x, sprites, colors }) {
  const { bolt: age, seed } = phase;
  const tip = { x, y: effect.y, seed, sprites };
  drawFlash(painter, { age, color: colors.strike[0] });
  if (age < BOLT) {
    drawBolt(painter, { ...tip, colors: colors.strike });
  }

  if (age < ORB) {
    const orb = { x: x - 9, y: effect.y - 9, alpha: 0.8 };
    drawFx(painter, sprites, 'fx-orb', { ...orb, blend: 'source-over' });
  }

  if (effect.crawl && age < CRAWL) {
    const crawlX = Math.round(effect.crawl.x + x - effect.x);
    drawCrawl(painter, { crawl: effect.crawl, x: crawlX, share: (age + 1) / CRAWL, sprites });
  }

  drawSparks(painter, { ...tip, age, life: LIFE, color: colors.strike[0] });
}

// a bolt on a mast (`x` on its zone's road, `y` the tip's row): its tip hums and glows, arcs
// jump on it, then the bolt falls on it and the whole screen flashes
export function drawStrike(painter, { effect, tick, cameraX, colors, sprites = null }) {
  const phase = strikePhase(effect, tick);
  if (!phase) {
    return;
  }

  const x = Math.round(effect.x - cameraX);
  if (phase.hum === undefined) {
    drawFall(painter, { effect, phase, x, sprites, colors });
  } else {
    const tip = { x, y: effect.y, age: phase.age, sprites };
    drawHum(painter, { ...tip, share: phase.hum, colors: colors.strike });
    drawArcs(painter, { ...tip, left: phase.left });
  }

  painter.alpha(1);
}
