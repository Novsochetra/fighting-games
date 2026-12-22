// a click picks what is drawn under it: the pixels of each thing's picture are read once, and a
// click within a couple of world pixels of one that shows counts, so thin things (a rope, a reed)
// can be caught too
const SOLID = 24;
const REACH = 2;

function readMask(doc, image) {
  const canvas = doc.createElement('canvas');
  Object.assign(canvas, {
    width: image.naturalWidth || image.width,
    height: image.naturalHeight || image.height,
  });
  const context = canvas.getContext('2d', { willReadFrequently: true });
  context.drawImage(image, 0, 0);

  return {
    width: canvas.width,
    height: canvas.height,
    alpha: context.getImageData(0, 0, canvas.width, canvas.height).data,
  };
}

export function createMasks(doc) {
  const masks = new WeakMap();

  return (image) => {
    if (!masks.has(image)) {
      masks.set(image, readMask(doc, image));
    }

    return masks.get(image);
  };
}

const inBox = ({ left, top, width, height }, x, y, reach = 0) =>
  x >= left - reach && x < left + width + reach && y >= top - reach && y < top + height + reach;

function shows(mask, x, y, solid) {
  return (
    x >= 0 &&
    y >= 0 &&
    x < mask.width &&
    y < mask.height &&
    mask.alpha[(y * mask.width + x) * 4 + 3] >= solid
  );
}

function touches(found, point, maskOf) {
  if (!found.mask) {
    return inBox(found.box, point.x, point.y);
  }

  const mask = maskOf(found.mask.image);
  const { sx, sy, density = 1 } = found.mask;
  const x = (Math.floor(point.x) - found.box.left) * density + sx;
  const y = (Math.floor(point.y) - found.box.top) * density + sy;
  for (let dy = -REACH; dy <= REACH; dy++) {
    for (let dx = -REACH; dx <= REACH; dx++) {
      const within = inBox(found.box, point.x + dx, point.y + dy);
      if (within && shows(mask, x + dx * density, y + dy * density, found.mask.solid ?? SOLID)) {
        return true;
      }
    }
  }

  return false;
}

// what is under the point, the thing drawn last first
export function thingsAt(things, point, maskOf) {
  return things
    .map((found, order) => ({ found, order }))
    .filter(
      ({ found }) => inBox(found.box, point.x, point.y, REACH) && touches(found, point, maskOf),
    )
    .sort((first, second) => second.found.layer - first.found.layer || second.order - first.order)
    .map(({ found }) => found);
}

// a click again on the spot of the last one picks the next thing down there, round and round
export function nextPick(under, picked) {
  const at = under.findIndex((found) => found.key === picked);

  return under[(at + 1) % under.length] ?? null;
}
