const numberOf = (hex) => parseInt(hex.slice(1), 16);

const bytesOf = (hex) => {
  const number = numberOf(hex);

  return [number >> 16, (number >> 8) & 255, number & 255];
};

// which ink of a sheet becomes which, in pairs of colors, and the name its copies are kept under
export function recolouring(id, pairs) {
  return { id, inks: new Map(pairs.map(([from, to]) => [numberOf(from), bytesOf(to)])) };
}

export function recolourPixels(data, { inks }) {
  for (let i = 0; i < data.length; i += 4) {
    const become = data[i + 3] && inks.get((data[i] << 16) | (data[i + 1] << 8) | data[i + 2]);
    if (become) {
      data.set(become, i);
    }
  }
}

// a copy of one frame in other inks: a blend would move every tone of it the same way, her pale skin too
export function paintRecoloured(canvas, { image, sx, sy, width, height, recolour }) {
  const context = canvas.getContext('2d');
  context.globalCompositeOperation = 'source-over';
  context.clearRect(0, 0, width, height);
  context.drawImage(image, sx, sy, width, height, 0, 0, width, height);

  const pixels = context.getImageData(0, 0, width, height);
  recolourPixels(pixels.data, recolour);
  context.putImageData(pixels, 0, 0);
}
