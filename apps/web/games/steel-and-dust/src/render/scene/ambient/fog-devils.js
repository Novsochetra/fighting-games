import { drawFx } from './fx-sprite.js';

const PUFFS = 7;
const HEIGHT = 62;
const FOG = { blend: 'source-over' };

function puffOf(devil, { i, tick, cameraX }) {
  const share = i / (PUFFS - 1);
  const size = Math.round(26 + share * 22);
  const swing = Math.sin(tick * 0.25 + i * 1.3) * (3 + share * 6);

  return {
    ...FOG,
    x: devil.x - cameraX + swing - size / 2,
    y: devil.y - share * HEIGHT - size * 0.8,
    width: size,
    height: Math.round(size * 0.8),
    alpha: 0.92,
  };
}

// the stand-in boss's dust devils would be desert dust: on Bokor's roof they are the fog's puffs
export function drawFogDevils(painter, { tick, game, sprites }) {
  const cameraX = game?.camera?.x ?? 0;
  for (const devil of (game?.projectiles ?? []).filter((shot) => shot.kind === 'dustDevil')) {
    for (let i = 0; i < PUFFS; i++) {
      drawFx(painter, sprites, 'tide-part-0', puffOf(devil, { i, tick, cameraX }));
    }
  }
}
