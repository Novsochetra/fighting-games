import { BOAT_KINDS } from '../../../data/boats.js';
import { drawFx } from './fx-sprite.js';

const LAID_ON = 'source-over';
// over the last of the way in, the water a boat pushes dies down
const SETTLES = 46;

export const frameOf = ({ frames, period }, tick, late = 0) =>
  frames[Math.floor(tick / period + late) % frames.length];

export function headway(boat) {
  return boat.sailing ? Math.min(1, Math.max(0, (boat.mooring - boat.x) / SETTLES)) : 0;
}

export const leftOf = (boat) => Math.round(boat.x - BOAT_KINDS[boat.kind].deckLeft);

function drawBow(painter, { spray, boat, tick, sprites, worldX, number }) {
  const { bow } = spray;
  const x = leftOf(boat) + bow.at[boat.kind] - worldX;
  const name = frameOf(bow, tick, number * 1.4);
  drawFx(painter, sprites, name, { x, y: bow.y, alpha: bow.alpha * headway(boat), blend: LAID_ON });
}

// drops run off the blocks as the wet rope slides through them
function drawDrops(painter, { spray, boat, tick, sprites, worldX, number }) {
  const { drops } = spray;
  drops.at[boat.kind].forEach((column, i) => {
    const x = leftOf(boat) + column - worldX;
    const name = frameOf(drops, tick, number * 1.7 + i * 2.3);
    drawFx(painter, sprites, name, { x, y: drops.y, alpha: headway(boat), blend: LAID_ON });
  });
}

// the length of a hull slides by what stands in the water; only its bow and its stern slap it
export function slapAt(boat, x, reach) {
  const left = leftOf(boat);
  const ends = [left, left + BOAT_KINDS[boat.kind].deckLeft * 2 + boat.width];
  const past = Math.min(...ends.map((end) => Math.abs(end - x)));

  return Math.max(0, 1 - past / reach) * headway(boat);
}

function drawSlaps(painter, { spray, boats, tick, sprites, worldX, zoneLeft }) {
  const { slaps } = spray;
  slaps.at.forEach((spot, i) => {
    const x = zoneLeft + spot;
    const hard = Math.max(0, ...boats.map((boat) => slapAt(boat, x, slaps.reach)));
    if (hard > 0) {
      const alpha = Math.min(1, hard * 1.6);
      const box = { x: x - slaps.half - worldX, y: slaps.y, alpha, blend: LAID_ON };
      drawFx(painter, sprites, frameOf(slaps, tick, i), box);
    }
  });
}

export function drawBoatSpray(painter, scene) {
  const { boats } = scene;
  const { spray } = scene.effect;
  if (!spray) {
    return;
  }

  boats.filter(headway).forEach((boat, number) => {
    drawBow(painter, { ...scene, spray, boat, number });
    drawDrops(painter, { ...scene, spray, boat, number });
  });
  drawSlaps(painter, { ...scene, spray });
}
