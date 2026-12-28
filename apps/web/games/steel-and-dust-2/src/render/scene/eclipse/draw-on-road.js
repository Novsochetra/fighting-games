import { VIEW_WIDTH } from '../../../config.js';
import { laidStones } from '../../tiles/laid-stretches.js';
import { deckSpot, decksInView } from '../../tiles/tile-decks.js';
import { drawFlecks, placeFlecks } from './flecks.js';
import { eclipseColors } from './eclipse-colors.js';
import { lightNow } from './light-now.js';
import { keptRim } from './rims.js';

function drawStoneRims(context, eclipse, { laid, cameraX, colors }) {
  for (const stretch of laid) {
    const left = Math.max(stretch.from, cameraX);
    const width = Math.min(stretch.to, cameraX + VIEW_WIDTH) - left;
    if (width > 0) {
      const rim = keptRim(eclipse, stretch.canvas, { colors: colors.rim, cut: true });
      const box = [width, stretch.height];
      context.drawImage(rim, left - stretch.from, 0, ...box, left, 0, ...box);
    }
  }
}

function drawDeckRims(context, eclipse, { game, backdrop, cameraX, colors }) {
  const road = { terrain: game.terrain, decks: backdrop.tiles?.decks, cameraX };
  for (const { deck, art } of decksInView(road)) {
    const { left, top } = deckSpot(deck, { art, fighters: game.fighters });
    context.drawImage(keptRim(eclipse, art.image, { colors: colors.rim }), left, top);
  }
}

const fleckGroups = (mission, eclipse) =>
  mission.zones.flatMap((zone) => placeFlecks(zone, eclipse.zones[zone.scene]?.flecks));

export function drawEclipseOnRoad(painter, scene) {
  const { eclipse } = scene.backdrop ?? {};
  if (!eclipse) {
    return;
  }

  const { context } = painter;
  const { game, mission, backdrop, cameraX } = scene;
  const colors = eclipseColors(mission);

  const light = lightNow(scene);
  const laid = laidStones(backdrop.tiles);
  if (light.rim > 0) {
    context.globalAlpha = light.rim;
    drawStoneRims(context, eclipse, { laid, cameraX, colors });
    drawDeckRims(context, eclipse, { game, backdrop, cameraX, colors });
    context.globalAlpha = 1;
  }

  if (light.flecks > 0) {
    const stoneAt = (x) => laid.find(({ from, to }) => x >= from && x < to) ?? null;
    const groups = fleckGroups(mission, eclipse);
    drawFlecks(context, eclipse, { groups, cameraX, tick: game.tickCount, light, colors, stoneAt });
  }
}
