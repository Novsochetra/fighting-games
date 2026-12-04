import { VIEW_HEIGHT } from '../../config.js';
import { TILE, drawCell, tileHash } from '../tiles/tile-cells.js';

// cracks run across a floor about to give, and partway through its brace it sags
const SAG_AT = 20 / 36;
const SAG = 3;
const SLAB_RISE = 1;
const SLAB_TURN = 10;
const SLAB_PIECES = ['top', 'fill', 'deep', 'fill'];

function drawCracks(painter, { x, width, floor, colors }) {
  painter.use(colors.crack);
  for (let joint = x + 6; joint < x + width - 4; joint += 11) {
    const lean = tileHash(joint, floor) % 5;
    painter.rect(joint, floor, 2, 3);
    painter.rect(joint + 2, floor + 3, lean, 2);
    painter.rect(joint + 2 + lean, floor + 5, 2, 4);
  }
}

const BURST_TICKS = 24;
const PIT_LIGHT = 0.6;

// the hole the floor leaves: a dark pit, the laterite under the paving broken off down its sides
// and the paving's own end at its lips, and a burst of dust as it goes
function drawHole(painter, { spot, kit, colors, since }) {
  const { x, width, floor } = spot;
  // the pit is slate dark, not black: the shaft's dark under the wash of the light going
  painter.use(colors.shaft).rect(x, floor, width, VIEW_HEIGHT - floor);
  painter
    .alpha(PIT_LIGHT)
    .use(colors.wash)
    .rect(x, floor, width, VIEW_HEIGHT - floor);
  painter.alpha(1);

  if (kit) {
    for (let y = floor; y < VIEW_HEIGHT; y += TILE) {
      const seed = tileHash(x, y);
      drawCell(painter.context, kit, { piece: 'faceR', seed, x: x - TILE, y });
      drawCell(painter.context, kit, { piece: 'faceL', seed, x: x + width, y });
    }

    drawCell(painter.context, kit, { piece: 'capR', seed: 0, x: x - TILE, y: floor });
    drawCell(painter.context, kit, { piece: 'capL', seed: 0, x: x + width, y: floor });
  }

  if (since < BURST_TICKS) {
    drawBurst(painter, { spot, colors, since });
  }
}

function drawBurst(painter, { spot, colors, since }) {
  const share = since / BURST_TICKS;
  painter.alpha(0.8 * (1 - share)).use(colors.dust);
  for (let puff = 0; puff < 9; puff++) {
    const px = spot.x + ((puff * 37) % spot.width);
    const rise = Math.round(share * (14 + (puff % 4) * 6));
    painter.rect(px - 2, spot.floor - rise - 2, 4 + (puff % 3), 3);
  }

  painter.alpha(1);
}

// the floor in the zone left, as its heroes go: cracking, sagging, then a hole where it was
export function drawBreakingFloor(painter, { spot, ride, kit, colors }) {
  if (ride.time >= ride.brace) {
    drawHole(painter, { spot, kit, colors, since: ride.time - ride.brace });

    return;
  }

  const { x, width, floor } = spot;
  const sag = ride.time >= ride.brace * SAG_AT ? SAG : 0;
  if (sag && kit) {
    painter.use(colors.shaft).rect(x, floor, width, sag);
    for (let column = 0; column * TILE < width; column++) {
      const seed = tileHash(column, floor);
      drawCell(painter.context, kit, { piece: 'top', seed, x: x + column * TILE, y: floor + sag });
    }
  }

  drawCracks(painter, { x, width, floor: floor + sag, colors });
}

// the slabs of the broken floor fall with the heroes, a little slower, tumbling as they go
export function drawSlabs(painter, { ride, kit, count }) {
  const falling = ride.time - ride.brace;
  if (!kit || falling < 0) {
    return;
  }

  const { x, width } = ride.carrier;
  for (let slab = 0; slab < count; slab++) {
    const seed = tileHash(slab, ride.length);
    const slabX = x + Math.round(((slab + 0.5) * width) / count) - TILE / 2 + (seed % 7) - 3;
    const rise = falling * SLAB_RISE * (0.6 + (seed % 5) / 10);
    const turn = Math.floor((falling + slab * 3) / SLAB_TURN) % SLAB_PIECES.length;
    const y = Math.round(ride.to.floor + 10 + (seed % 9) - rise);
    drawCell(painter.context, kit, { piece: SLAB_PIECES[turn], seed, x: slabX, y });
  }
}
