import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { eclipseColors } from './eclipse-colors.js';
import { lampsOn, lampStrength } from './lamps.js';
import { lightNow } from './light-now.js';
import { layLightMap } from './light-map.js';
import { drawLamp } from './lamp-light.js';
import { drawPool } from './light-pools.js';
import { placesShown } from './places-shown.js';
import { sunOut } from './sun-out.js';

const MARGIN = 64;
const WARMTH = 0.3;

const onScreen = ({ x, y }) =>
  x > -MARGIN && x < VIEW_WIDTH + MARGIN && y > -MARGIN && y < VIEW_HEIGHT + MARGIN;

function lampsShown(scene) {
  const { game } = scene;
  const lamps = lampsOn(scene);

  return placesShown(scene).flatMap(({ from, to, cameraX, offsetY }) =>
    lamps
      .filter(({ x }) => x >= from && x < to)
      .map((lamp) => ({
        lamp: { ...lamp, worldX: lamp.x, worldY: lamp.y, x: lamp.x - cameraX, y: lamp.y + offsetY },
        strength: lampStrength(lamp, game),
      }))
      .filter(({ lamp, strength }) => strength > 0 && onScreen(lamp)),
  );
}

const peopleShown = ({ game, cameraX }) =>
  game.fighters
    .filter((fighter) => !fighter.removed && fighter.state !== 'ko')
    .map(({ x, y }) => ({ x: Math.round(x - cameraX), y: Math.round(y) }))
    .filter(onScreen);

// warmth is added after the shade is laid, so what a lamp lights is brighter than the day left round it, as is what
// stands before the sun
function addWarmth(context, eclipse, { light, lamps, sun, people, colors }) {
  context.globalCompositeOperation = 'lighter';
  for (const { lamp, strength } of lamps) {
    const alpha = strength * light.lamps * WARMTH;
    drawLamp(context, eclipse, { lamp, color: colors.lamps[lamp.color].glow, alpha, people });
  }

  drawPool(context, eclipse, {
    ...sun,
    radius: 84,
    fall: 'air',
    color: colors.glare,
    alpha: light.glare,
  });
}

// one picture multiplied onto the whole screen, under the HUD, in place of a zone's grade
export function drawEclipseLight(painter, scene) {
  const { eclipse } = scene.backdrop;
  const { context } = painter;
  const colors = eclipseColors(scene.mission);
  const out = sunOut(scene);
  const now = lightNow(scene);
  const light = { ...now, hole: now.hole * out, glare: now.glare * out };

  const lamps = lampsShown(scene);
  const { sun } = eclipse;
  const people = peopleShown(scene);

  const map = layLightMap(eclipse, { light, sun, lamps, people, colors });

  context.save();
  context.globalCompositeOperation = 'multiply';
  context.globalAlpha = 1;
  context.drawImage(map, 0, 0);
  addWarmth(context, eclipse, { light, lamps, sun, people, colors });
  context.restore();
}
