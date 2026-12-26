import { FX_SCALE, FX_SPRITES } from '../../../../data/fx-sprites.js';
import { shapeInTheDeep } from '../../../fighters/false-naga-deep.js';
import { drawInLake } from '../../../fighters/false-naga-lake.js';
import { clipped, underTheLine } from '../../../fighters/false-naga-waters.js';

// what burns on the long dark shape shines through the lake over it: its eye, its seams and the edges of
// its hood, laid once more over the water
export function drawDeepLight(painter, { effect, game, cameraX, zoneLeft = 0, sprites }) {
  const swim = game?.boss?.pool?.swim;
  const shape = swim && shapeInTheDeep(game, swim);
  const piece = shape && sprites?.[effect.burns[shape.name][shape.frame]];
  if (!piece?.ready) {
    return;
  }

  const { context } = painter;
  const { anchorX, anchorY } = FX_SPRITES[shape.name];
  context.save();
  context.translate(-cameraX - zoneLeft, 0);
  drawInLake(painter, { game, stones: sprites[effect.stones] }, (sheet) =>
    clipped(sheet, underTheLine(game), () => {
      sheet.context.translate(shape.x, shape.y);
      sheet.context.scale(shape.facing < 0 ? -FX_SCALE : FX_SCALE, FX_SCALE);
      sheet.context.drawImage(piece.image, -anchorX, -anchorY);
    }),
  );
  context.restore();
}
