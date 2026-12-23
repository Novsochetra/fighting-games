import { AP_COLORS } from '../../art/ap-colors.js';
import { drawHeart } from '../fx/ghost-glow.js';
import { fenceSprite } from '../scene/lake-props.js';
import { drawLakeFrame } from '../scene/lake-sprites.js';

const GLOW = { comes: 10, least: 0.6, rate: 0.16 };
// where in the heap a thorn catches her light, and how big its glint is as it comes and goes
const GLINTS = [
  { x: -15, y: -11 },
  { x: 3, y: -25 },
  { x: 14, y: -15 },
];
const TWINKLE = { every: 30, apart: 11, sizes: [3, 5, 5, 3], beat: 3 };
// each sheet of thorns as it looks in her light, made once
const litSheets = new WeakMap();

function laid(context, blend, draw) {
  context.globalCompositeOperation = blend;
  draw();
}

const sheetOf = (stamps, { width, height }) => {
  const canvas = stamps.createCanvas(width, height);

  return { canvas, context: canvas.getContext('2d') };
};

// a pale line along the upper side of every cane that has air over it
function rimOf(stamps, image) {
  const { canvas, context } = sheetOf(stamps, image);
  context.drawImage(image, 0, 0);
  laid(context, 'source-in', () => {
    context.fillStyle = AP_COLORS.mote;
    context.fillRect(0, 0, image.width, image.height);
  });
  laid(context, 'destination-out', () => context.drawImage(image, 0, 1));

  return canvas;
}

// and the canes inside the heap by their own lit sides: what is pale in them shines, what is dark stays so
function inHerLight(stamps, image) {
  const { canvas, context } = sheetOf(stamps, image);
  context.drawImage(image, 0, 0);
  laid(context, 'multiply', () => context.drawImage(image, 0, 0));
  laid(context, 'color', () => {
    context.fillStyle = AP_COLORS.motes[1];
    context.fillRect(0, 0, image.width, image.height);
  });
  laid(context, 'destination-in', () => context.drawImage(image, 0, 0));
  laid(context, 'source-over', () => context.drawImage(rimOf(stamps, image), 0, 0));

  return canvas;
}

function litSheet(stamps, image) {
  if (!litSheets.has(image)) {
    litSheets.set(image, inHerLight(stamps, image));
  }

  return litSheets.get(image);
}

function drawGlints(context, { x, y }, time) {
  GLINTS.forEach((glint, i) => {
    const beat = (time + i * TWINKLE.apart) % TWINKLE.every;
    const size = TWINKLE.sizes[Math.floor(beat / TWINKLE.beat)];
    if (size) {
      drawHeart(context, { x: x + glint.x, y: y + glint.y, size });
    }
  });
}

function drawGlow(painter, sheets, { sprite, time }) {
  const { context, stamps } = painter;
  const image = sheets?.images[sprite.name];
  if (!stamps || !sheets?.ready[sprite.name]) {
    return;
  }

  const lit = { ready: sheets.ready, images: { [sprite.name]: litSheet(stamps, image) } };
  const swell = GLOW.least + (1 - GLOW.least) * (0.5 - 0.5 * Math.cos(time * GLOW.rate));
  context.save();
  context.globalCompositeOperation = 'lighter';
  context.globalAlpha = Math.min(1, time / GLOW.comes) * swell;
  drawLakeFrame(context, lit, sprite);
  context.restore();
}

const isShowingWay = ({ state, move, moveTime }) =>
  state === 'attack' && move?.beats === 'swoop' && moveTime < move.startup;

// the thorns that will catch her as she comes light up while she shows her way
export function drawApThornLight(painter, { game, sheets }) {
  for (const { def, state, move, moveTime, ai } of game.fighters) {
    const fence = def?.floats && isShowingWay({ state, move, moveTime }) && ai.swoop?.caughtBy;
    if (fence) {
      const sprite = fenceSprite(game, fence);
      drawGlow(painter, sheets, { sprite, time: moveTime });
      drawGlints(painter.context, sprite, moveTime);
    }
  }
}
