// how a canvas lays one pixel on another, colours 0 to 255 and cover 0 to 1, both kept unmixed
const MIXES = {
  multiply: (under, over) => (under * over) / 255,
  screen: (under, over) => under + over - (under * over) / 255,
};

const plain = (_, over) => over;

function layOver(data, at, { over, cover, mix }) {
  const under = data[at + 3];
  const both = cover + under * (1 - cover);
  for (let i = 0; i < 3 && both > 0; i++) {
    const top = over[i] * (1 - under) + mix(data[at + i], over[i]) * under;
    data[at + i] = (top * cover + data[at + i] * under * (1 - cover)) / both;
  }

  data[at + 3] = both;
}

function add(data, at, { over, cover }) {
  const under = data[at + 3];
  const both = Math.min(1, under + cover);
  for (let i = 0; i < 3 && both > 0; i++) {
    data[at + i] = Math.min(255, (data[at + i] * under + over[i] * cover) / both);
  }

  data[at + 3] = both;
}

const KEEPERS = {
  'destination-in': (data, at, { cover }) => (data[at + 3] *= cover),
  'destination-out': (data, at, { cover }) => (data[at + 3] *= 1 - cover),

  'source-in': (data, at, { over, cover }) => {
    data.set(over, at);
    data[at + 3] *= cover;
  },
};

// a blend that keeps only what is under the shape clears the canvas round it too
export const clearsRound = (name) => name === 'destination-in' || name === 'source-in';

export function blendPixel(name) {
  if (name === 'lighter') {
    return add;
  }

  return (
    KEEPERS[name] ??
    ((data, at, pixel) => layOver(data, at, { ...pixel, mix: MIXES[name] ?? plain }))
  );
}
