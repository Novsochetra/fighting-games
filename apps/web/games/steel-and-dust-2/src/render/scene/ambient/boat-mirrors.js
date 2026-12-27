import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { isConvoy } from '../../../sim/hazards/boat-motion.js';
import { boatsUnderWay, openWaterBetweenPiers } from '../boats-under-way.js';
import { drawBoatSpray, frameOf, headway, leftOf } from './boat-spray.js';
import { drawFx } from './fx-sprite.js';

// a mirror's picture is as wide as the boat's own, so it lies straight under it
function drawMirrors(painter, { effect, tick, sprites, boats, worldX }) {
  for (const boat of boats) {
    const frames = effect.mirrors[boat.kind];
    if (frames) {
      const name = frameOf({ frames, period: effect.period }, tick);
      const x = leftOf(boat) - worldX;
      drawFx(painter, sprites, name, { x, y: effect.y, alpha: effect.alpha, blend: 'source-over' });
    }
  }
}

function drawConvoyWake(painter, { effect, tick, sprites, boats, worldX }) {
  const [last] = boatsUnderWay({ boats, cameraX: worldX }).sort(
    (first, second) => first.x - second.x,
  );
  const name = last && frameOf(effect.wake, tick);
  const image = sprites?.[name]?.image;
  if (image) {
    const x = leftOf(last) + effect.wake.under - worldX;
    drawFx(painter, sprites, name, {
      x: x - image.width,
      y: effect.wake.y,
      alpha: effect.wake.alpha * headway(last),
      blend: 'source-over',
    });
  }
}

export function drawBoatMirrors(painter, { effect, tick, cameraX, sprites, game, zoneLeft = 0 }) {
  const boats = (game?.boats ?? []).filter(isConvoy);
  const water = boats.length ? openWaterBetweenPiers(game.terrain?.water, boats[0]) : null;
  if (!water) {
    return;
  }

  const worldX = cameraX + zoneLeft;
  const { context } = painter;
  const from = Math.max(0, water.from - worldX);
  context.save();
  context.beginPath();
  context.rect(from, 0, Math.min(VIEW_WIDTH, water.to - worldX) - from, VIEW_HEIGHT);
  context.clip();

  const scene = { effect, tick, sprites, boats, worldX, zoneLeft };
  drawConvoyWake(painter, scene);
  drawMirrors(painter, scene);
  drawBoatSpray(painter, scene);
  context.restore();
}
