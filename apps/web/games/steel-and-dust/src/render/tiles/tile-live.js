import { drawLights } from '../scene/scene-lights.js';
import { drawBolting } from './tile-bolting.js';
import { dressLights } from './tile-dress.js';

// a piece that wakes with the zone's boss (a face in the wall) is drawn each frame, lit while the
// boss is up
function drawAwake(context, { piece, look }) {
  const { art, left, top } = piece;
  const picture = look.bossAwake && art.awake?.ready ? art.awake : art;
  context.drawImage(picture.image, left, top);

  if (look.bossAwake && art.lit) {
    const lights = dressLights([piece]);
    drawLights(context, { halo: look.halo, lights, x: 0, tick: look.tick });
  }
}

// a root, vine or rope hung from the sky sways a pixel or two in the air
function drawSwaying(context, { piece, look }) {
  const { art, left, top } = piece;
  const sway = Math.round(1.5 * Math.sin(look.tick / 45 + left * 0.13));
  context.drawImage(art.image, left + sway, top);
}

export function drawLive(context, { live, look }) {
  for (const piece of live) {
    if (piece.sways) {
      drawSwaying(context, { piece, look });
    } else if (piece.art.bolts) {
      drawBolting(context, { piece, look });
    } else {
      drawAwake(context, { piece, look });
    }
  }
}
