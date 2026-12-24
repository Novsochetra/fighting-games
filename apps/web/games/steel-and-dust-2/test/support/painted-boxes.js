import { PAINTED_BACKDROPS } from '../../src/data/backdrops/index.js';
import { readPngAlpha } from './png-alpha.js';

const BACKDROPS = new URL('../../assets/backdrops/', import.meta.url);

// the names of a road's pictures that drawLayerPicture lays
function layerNames({ scenes = {} }) {
  const layers = Object.values(scenes).flatMap(({ layers: behind = [], fronts = [] }) => [
    ...behind,
    ...fronts,
  ]);

  return [...new Set(layers.map(({ name }) => name))].sort();
}

function isRowPainted({ width, alpha }, y) {
  for (let x = 0; x < width; x++) {
    if (alpha(x, y) > 0) {
      return true;
    }
  }

  return false;
}

function isColumnPainted({ alpha }, x, [top, bottom]) {
  for (let y = top; y <= bottom; y++) {
    if (alpha(x, y) > 0) {
      return true;
    }
  }

  return false;
}

const upTo = (count) => Array.from({ length: count }, (_, i) => i);

// null for a picture painted to all its edges, which has nothing to leave out
function paintedBoxOf(folder, name) {
  const image = readPngAlpha(new URL(`${folder}/${name}.png`, BACKDROPS));
  const { width, height } = image;
  const rows = upTo(height).filter((y) => isRowPainted(image, y));
  if (!rows.length) {
    return [0, 0, 0, 0];
  }

  const [top, bottom] = [rows[0], rows.at(-1)];
  const isPainted = (x) => isColumnPainted(image, x, [top, bottom]);
  const left = upTo(width).find(isPainted);
  const right = upTo(width).findLast(isPainted);
  const box = [left, top, right - left + 1, bottom - top + 1];

  return box[2] === width && box[3] === height ? null : box;
}

function boxesOf(backdrop) {
  const boxes = layerNames(backdrop).map((name) => [name, paintedBoxOf(backdrop.folder, name)]);

  return Object.fromEntries(boxes.filter(([, box]) => box));
}

export const paintedBoxes = () =>
  Object.fromEntries(
    Object.values(PAINTED_BACKDROPS)
      .map((backdrop) => [backdrop.folder, boxesOf(backdrop)])
      .filter(([, boxes]) => Object.keys(boxes).length),
  );
