import { loadBackdropImage } from '../backdrop-image.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';

// how far the dark reaches past the picture's edges, so a shaken frame shows no bright line there
export const DARK_MARGIN = 12;

function sheetNames({ planes, loose, great, gust, hole, glow, smoke, fires }) {
  const names = [...Object.values(planes), loose, great, hole, glow, smoke].map(
    ({ sheet }) => sheet,
  );
  const burning = Object.values(fires).flatMap(({ base, flame }) => [base, flame]);

  return [...new Set([...names, gust, ...burning].filter(Boolean))];
}

function darkCanvas({ createCanvas }) {
  const canvas = createCanvas(VIEW_WIDTH + DARK_MARGIN * 2, VIEW_HEIGHT + DARK_MARGIN * 2);

  return { canvas, context: canvas.getContext('2d') };
}

// what a road whose zones have a `batStream` or `fires` draws them from: one sheet each, blitted in
// a few wide pieces, and the canvas its dark is cut on
export function loadBatStream(loaders, spec) {
  if (!spec.batStream) {
    return null;
  }

  const load = (name) => [name, loadBackdropImage(loaders, `${spec.folder}/fx/${name}.png`)];

  return {
    spec: spec.batStream,
    sheets: Object.fromEntries(sheetNames(spec.batStream).map(load)),
    dark: darkCanvas(loaders),
  };
}

export const batStreamPieces = (art) => (art ? Object.values(art.sheets) : []);

// one cell of a sheet, or nothing until the sheet is in
export function drawCell(context, sheet, { cell, column = 0, row = 0, x, y, scale = 1 }) {
  if (!sheet?.ready) {
    return;
  }

  const [width, height] = cell;
  const source = [column * width, row * height, width, height];
  context.drawImage(sheet.image, ...source, x, y, width * scale, height * scale);
}
