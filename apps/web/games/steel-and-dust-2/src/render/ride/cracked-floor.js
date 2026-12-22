import { tileHash } from '../tiles/tile-cells.js';

const CRACK_EVERY = 13;
const PUFF_EVERY = 46;
const PUFF_LIFE = 30;

function drawCrack(painter, { joint, floor, colors }) {
  const seed = tileHash(joint, floor);
  const lean = (seed % 7) - 3;
  const depth = 3 + (seed % 3);

  painter.use(colors.crack).rect(joint, floor, 2, 1);

  for (let row = 1; row <= depth; row++) {
    const x = joint + Math.round((lean * row) / depth);
    painter.use(colors.crack).rect(x, floor + row, 1, 1);
    painter.use(colors.dust).rect(x + 1, floor + row, 1, 1);
  }

  if (seed % 3 === 0) {
    painter.use(colors.crack).rect(joint + 2, floor + 1, 3 + (seed % 4), 1);
  }
}

function drawPuff(painter, { joint, floor, colors, age }) {
  const share = age / PUFF_LIFE;
  const rise = Math.round(share * 14);
  const size = 3 + Math.round(share * 4);

  painter.alpha(0.85 * (1 - share)).use(colors.dust);
  painter.rect(joint - Math.floor(size / 2), floor - rise - size, size, size);
  painter.rect(joint + 2, floor - Math.round(rise * 0.6) - 1, 1, 1);
  painter.alpha(1);
}

export function drawCrackedFloor(painter, { spot, tick, colors, shaking = false }) {
  const { x, width, floor } = spot;
  const joints = [];
  for (let joint = x + 5; joint < x + width - 4; joint += CRACK_EVERY) {
    joints.push(joint);
    drawCrack(painter, { joint, floor, colors });
  }

  const every = shaking ? PUFF_EVERY / 4 : PUFF_EVERY;
  joints.forEach((joint, index) => {
    const age = (tick + index * 17) % every;
    if (age < PUFF_LIFE) {
      drawPuff(painter, { joint, floor, colors, age });
    }
  });
}
