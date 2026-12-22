import { drawFx } from './fx-sprite.js';

const FOG = { blend: 'source-over' };
const ARC_PUFFS = 6;
const ARC_LENGTH = 66;

function arcPuffOf(bolt, { i, cameraX }) {
  const size = 36 - i * 3;
  const back = (i * ARC_LENGTH) / ARC_PUFFS;

  return {
    ...FOG,
    x: bolt.x - cameraX - bolt.direction * back - size / 2,
    y: bolt.y - size * 0.5,
    width: size,
    height: size,
    alpha: 0.95,
  };
}

// the stand-in's thunder bolt would be lightning: here it is his lantern's light
function drawLanternArc(painter, bolt, { cameraX, sprites, colors }) {
  for (let i = 0; i < ARC_PUFFS; i++) {
    drawFx(painter, sprites, 'tide-part-0', arcPuffOf(bolt, { i, cameraX }));
  }

  const head = Math.round(bolt.x - cameraX);
  const y = Math.round(bolt.y);
  const [amber, hot] = colors.lamps;
  const half = (ARC_LENGTH - 8) / 2;
  const span = (length) => Math.min(head, head - bolt.direction * length);

  painter
    .use(amber)
    .alpha(0.9)
    .rect(span(half), y - 1, half, 2);
  painter.alpha(0.6).rect(span(half * 2), y, half * 2, 1);
  painter
    .use(hot)
    .alpha(1)
    .rect(head - 2, y - 2, 4, 4);
  painter.alpha(1);
}

export function drawLanternArcs(painter, { game, sprites, colors }) {
  const cameraX = game?.camera?.x ?? 0;
  for (const bolt of (game?.projectiles ?? []).filter((shot) => shot.kind === 'thunderBolt')) {
    drawLanternArc(painter, bolt, { cameraX, sprites, colors });
  }
}
