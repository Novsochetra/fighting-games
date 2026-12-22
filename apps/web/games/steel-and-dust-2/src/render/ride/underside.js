import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { waterAt } from '../../data/missions/moats.js';
import { TILE, drawCell, tileHash } from '../tiles/tile-cells.js';
import { rideColors } from './ride-colors.js';

const SHADE = 6;

// the band of shade along the cut: across the whole screen, or, for a ride that asks
// (`shadeUnderGround`), under the ground's cells only, never across the open air beside them
function drawShade(painter, { lefts, top, colors, underGround }) {
  painter.use(colors.wash).alpha(0.45);
  if (underGround) {
    lefts.forEach((left) => painter.rect(left, top, TILE, SHADE));
  } else {
    painter.rect(0, top, VIEW_WIDTH, SHADE);
  }

  painter.alpha(1);
}

// under open sky the zone ahead comes down as a band cut off at its screen's foot: its kit's
// underside (`under`, and `hang` every other cell) is laid along that cut, in a band of shade,
// wherever the zone has ground (`underside` in the ride's art)
function drawUnderside(painter, { kit, terrain, cameraX, offsetY, colors, underGround }) {
  const top = offsetY + VIEW_HEIGHT;
  if (!kit || top >= VIEW_HEIGHT || top + TILE * 2 <= 0) {
    return;
  }

  const { context } = painter;
  const first = Math.floor(cameraX / TILE) * TILE;
  const lefts = [];
  for (let x = first; x < cameraX + VIEW_WIDTH; x += TILE) {
    if (!waterAt(terrain, x + TILE / 2)) {
      const seed = tileHash(x, 0);
      drawCell(context, kit, { piece: 'under', seed, x: x - cameraX, y: top });
      if (seed % 2) {
        drawCell(context, kit, { piece: 'hang', seed, x: x - cameraX, y: top + TILE });
      }

      lefts.push(x - cameraX);
    }
  }

  drawShade(painter, { lefts, top, colors, underGround });
}

export function drawArrivingUnderside(painter, { art, scene, direction, zone }) {
  if (art?.openAir && art.underside && direction > 0) {
    const colors = rideColors(scene.theme);
    const underGround = Boolean(art.shadeUnderGround);
    drawUnderside(painter, { ...zone, terrain: scene.game.terrain, colors, underGround });
  }
}
