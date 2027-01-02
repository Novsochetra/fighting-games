import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';

const WIDTH = VIEW_WIDTH * RENDER_SCALE;
const HEIGHT = VIEW_HEIGHT * RENDER_SCALE;
const ROOM = 40;

const blobOf = (canvas) => new Promise((resolve) => canvas.toBlob(resolve, 'image/png'));

function drawCell(doc, { image, cell, colors }) {
  const { left, top, width, height, anchor } = cell;
  const canvas = Object.assign(doc.createElement('canvas'), { width: WIDTH, height: HEIGHT });
  const context = canvas.getContext('2d');
  context.imageSmoothingEnabled = false;
  context.fillStyle = colors.backdrop;
  context.fillRect(0, 0, WIDTH, HEIGHT);

  const size = Math.floor(Math.min((WIDTH - ROOM) / width, (HEIGHT - ROOM) / height));
  const x = Math.floor((WIDTH - width * size) / 2);
  const y = Math.floor((HEIGHT - height * size) / 2);
  context.fillStyle = colors.line;
  context.fillRect(0, y + anchor.y * size, WIDTH, 1);
  context.fillRect(x + anchor.x * size, 0, 1, HEIGHT);

  context.drawImage(image, left, top, width, height, x, y, width * size, height * size);

  return blobOf(canvas);
}

// the pictures of one strip of a sheet, each as large as it fits, with lines through the spot the game puts on the floor
export async function showStrip(doc, { address, cells, colors }) {
  const image = Object.assign(new Image(), { src: address });
  await image.decode();

  return cells.map((cell, i) => ({
    ...{ picture: drawCell(doc, { image, cell, colors }), boxes: [], sounds: [], marks: [] },
    tell: { strip: `picture ${i + 1} of ${cells.length}`, holds: cell.ticks },
    focus: { x: VIEW_WIDTH / 2, y: VIEW_HEIGHT / 2 },
  }));
}
