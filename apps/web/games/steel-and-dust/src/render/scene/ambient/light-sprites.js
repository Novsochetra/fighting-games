import { VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';

function strengthAt(light, { tick, index }) {
  if (light.pulse) {
    const breath = Math.sin((tick / light.pulse) * Math.PI * 2 + index * 1.7);

    return light.alpha * (0.55 + 0.45 * breath);
  }

  const swing = light.flicker ?? 0.12;

  return light.alpha * (1 - swing + swing * Math.sin(tick * 0.07 + index * 1.7));
}

const onPlate = (light, cameraX) => cameraX * (light.parallax ?? 1);

const burns = (light, game) => !light.whenReady || Boolean(game?.stage?.exit);

function drawLight(painter, { light, index, tick, cameraX, sprites }) {
  const image = sprites?.[light.name]?.image;
  const width = light.width ?? image?.width ?? 0;
  const x = light.x - onPlate(light, cameraX) - width / 2;
  if (x < VIEW_WIDTH && x + width > 0) {
    const alpha = strengthAt(light, { tick, index });
    const height = light.height ?? image?.height;
    drawFx(painter, sprites, light.name, { x, y: light.y, width, height, alpha });
  }
}

export function drawLightSprites(painter, { effect, tick, cameraX, sprites, game }) {
  effect.lights.forEach((light, index) => {
    if (burns(light, game)) {
      drawLight(painter, { light, index, tick, cameraX, sprites });
    }
  });
}
