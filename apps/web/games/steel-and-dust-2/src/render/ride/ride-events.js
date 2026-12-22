import { RENDER_SCALE, VIEW_WIDTH } from '../../config.js';
import { drawFx } from '../scene/ambient/fx-sprite.js';
import { trait } from '../scene/ambient/motion.js';
import { drawArrows } from './ride-arrows.js';
import { rideColors } from './ride-colors.js';

const SPARK_LIFE = 70;
const BEAM_DROP = 260;
const BEAM_TRAIL = 6;

const shareOf = ({ during: [from, to] }, progress) => (progress - from) / (to - from);

// a struck arrow burns on in the wall after its volleys are over, till the wall takes it off screen
const isOn = (event, share) => share >= 0 && (share < 1 || event.kind === 'arrows');

function drawSparks(painter, { event, tick, colors }) {
  for (let i = 0; i < event.count; i++) {
    const age = (tick + Math.floor(trait(i, 0) * SPARK_LIFE)) % SPARK_LIFE;
    const x = trait(i, 1) * VIEW_WIDTH + Math.sin(tick / 9 + i) * 3;
    const y = 220 - age * (1.2 + trait(i, 2) * 1.4);
    const color = age < SPARK_LIFE / 3 ? colors.core : colors.ring;

    painter
      .alpha(1 - age / SPARK_LIFE)
      .use(color)
      .rect(Math.round(x), Math.round(y), 1, age % 9 < 5 ? 2 : 1);
  }

  painter.alpha(1);
}

function drawBeam(painter, { event, share, scene, colors }) {
  const picture = scene.backdrop.tiles?.dress[event.picture];
  if (!picture?.ready) {
    return;
  }

  const { width, height } = picture.image;
  const x = Math.round(event.x + share * 8);
  const y = Math.round(-height - 10 + share * share * BEAM_DROP);

  const sprites = scene.backdrop.zoneScenes?.fx;
  const glow = { x: x - 14, y: y - 22, width: width + 28, height: height + 40, alpha: 0.8 };
  drawFx(painter, sprites, event.glow, glow);

  painter.context.drawImage(picture.image, x, y);

  for (let i = 1; i <= BEAM_TRAIL; i++) {
    const dx = Math.round(trait(i, 5) * width);
    painter
      .alpha(1 - i / (BEAM_TRAIL + 1))
      .use(i % 2 ? colors.ring : colors.core)
      .rect(x + dx, y - i * 5, 1, 2);
  }

  painter.alpha(1);
}

export function drawRideEvents(painter, { scene, art, layout }) {
  if (!art?.events) {
    return;
  }

  painter.context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);

  const colors = rideColors(scene.theme);
  const tick = scene.game.tickCount;
  for (const event of art.events) {
    const share = shareOf(event, layout.progress);
    if (isOn(event, share)) {
      drawEvent(painter, { event, share, scene, layout, look: { colors, tick } });
    }
  }
}

function drawEvent(painter, { event, share, scene, layout, look }) {
  const { colors, tick } = look;

  if (event.kind === 'sparks') {
    drawSparks(painter, { event, tick, colors });
  } else if (event.kind === 'beam') {
    drawBeam(painter, { event, share, scene, colors });
  } else if (event.kind === 'arrows') {
    const sprites = scene.backdrop.zoneScenes?.fx;
    drawArrows(painter, { event, layout, tick, look: { colors, sprites } });
  }
}
