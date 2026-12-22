import { VIEW_WIDTH } from '../../../config.js';
import { cloudFlashAt } from './cloud-flash.js';
import { drawFx } from './fx-sprite.js';
import { shareShown } from './loops.js';
import { waterRowAt } from './water-row.js';

// a rim the lightning lays on what stands against the sky (`flash`: the zone's own `cloudFlash`)
// shows only while that flash lasts, as bright as it is
function strengthAt(light, { tick, index }) {
  if (light.flash) {
    return light.alpha * (cloudFlashAt(light.flash, tick)?.strength ?? 0);
  }

  if (light.pulse) {
    const breath = Math.sin((tick / light.pulse) * Math.PI * 2 + index * 1.7);

    return light.alpha * (0.55 + 0.45 * breath);
  }

  const swing = light.flicker ?? 0.12;

  return light.alpha * (1 - swing + swing * Math.sin(tick * 0.07 + index * 1.7));
}

const onPlate = (light, cameraX) => cameraX * (light.parallax ?? 1);

const burns = (light, game) => !light.whenReady || Boolean(game?.stage?.exit);

function boxOf(light, { cameraX, sprites }) {
  const image = sprites?.[light.name]?.image;
  const width = light.width ?? image?.width ?? 0;
  const x = light.x - onPlate(light, cameraX) - width / 2;

  return { x, y: light.y, width, height: light.height ?? image?.height };
}

// a lamp the flood reaches burns only while that lies under it (`shows`, as a loop's)
function shareLit(light, { game, zoneLeft = 0 }) {
  const line = light.shows ? waterRowAt(game, zoneLeft + light.x) : null;

  return line === null ? 1 : shareShown(light, line);
}

function drawLight(painter, { light, index }, air) {
  const { tick, cameraX, sprites } = air;
  const box = boxOf(light, { cameraX, sprites });
  const alpha = strengthAt(light, { tick, index }) * shareLit(light, air);
  if (alpha > 0 && box.x < VIEW_WIDTH && box.x + box.width > 0) {
    drawFx(painter, sprites, light.name, { ...box, alpha });
  }
}

export function drawLightSprites(painter, air) {
  air.effect.lights.forEach((light, index) => {
    if (burns(light, air.game)) {
      drawLight(painter, { light, index }, air);
    }
  });
}
