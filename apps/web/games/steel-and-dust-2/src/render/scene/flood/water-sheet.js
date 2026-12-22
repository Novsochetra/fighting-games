// where everything lies in the picture of a water (`fx/water-<look>`, 512 wide), which
// concepts/stages/phnom-da/scripts/pd_water.py packs and prints this table of. A strip runs across
// it whole, its frames one under another: [first row, rows, frames]
export const STRIPS = {
  body: [0, 104, 1],
  behind: [104, 16, 1],
  plume: [120, 64, 1],
  things: [184, 34, 1],
  wavelet: [218, 6, 1],
  silk: [224, 80, 6],
  glints: [704, 44, 4],
  crest: [880, 6, 4],
  froth: [904, 6, 4],
  back: [928, 30, 4],
};

// two frames of 256 side by side in each strip: the waves of running water, to the left, then right
export const RUSH = { top: 1048, width: 256, height: 21, frames: 4, line: 18 };

// a mark's frames stand side by side, in as many rows as they need: [first row, width, height, frames, its row on the waterline]
export const MARKS = {
  ring: [1132, 42, 7, 4, 3],
  wade: [1139, 44, 9, 4, 5],
  wake: [1148, 56, 12, 4, 8],
  'splash-s': [1160, 18, 12, 5, 11],
  'splash-l': [1172, 52, 38, 5, 37],
  surge: [1210, 150, 24, 4, 18],
  lap: [1258, 14, 6, 4, 3],
  'wake-back': [1264, 56, 12, 4, 8],
  'lap-back': [1276, 14, 6, 4, 3],
};

export const SHEET = { width: 512, height: 1282 };

// a strip tiled across [from, to), its column 0 `shift` px along the world, `rows` of it from its
// row `top`; never a clip, and two blits at most where the strip is as wide as the screen
export function drawStrip(context, image, { from, to, y, shift = 0, top = 0, rows = Infinity }) {
  const { width } = image;
  const height = Math.min(rows, image.height - top);
  for (let x = from; x < to;) {
    const sourceX = (((x - shift) % width) + width) % width;
    const run = Math.min(width - sourceX, to - x);
    context.drawImage(image, sourceX, top, run, height, x, y, run, height);
    x += run;
  }
}

const frameAt = (time, frames) => ((Math.floor(time) % frames) + frames) % frames;

// a strip of the sheet as it is at `time`, counted in frames; `skip` leaves out its first rows
export function layStrip(context, image, { name, time = 0, skip = 0, rows = Infinity, ...place }) {
  const [first, tall, frames] = STRIPS[name];
  const top = first + tall * frameAt(time, frames) + skip;
  drawStrip(context, image, { ...place, top, rows: Math.min(rows, tall - skip) });
}

export function stampMark(context, image, { name, frame, left, row }) {
  const [top, width, height, frames, line] = MARKS[name];
  const at = frameAt(frame, frames);
  const abreast = Math.floor(image.width / width);
  const from = [(at % abreast) * width, top + Math.floor(at / abreast) * height, width, height];
  context.drawImage(image, ...from, Math.round(left), row - line, width, height);
}

export function layRush(context, image, { from, to, row, rightward, time }) {
  const { top, width, height, frames, line } = RUSH;
  const frame = frameAt(time, frames);
  const left = (frame % 2) * width;
  const first = top + height * ((frame >> 1) + (rightward ? frames / 2 : 0));
  for (let x = from; x < to;) {
    const into = ((x % width) + width) % width;
    const run = Math.min(width - into, to - x);
    context.drawImage(image, left + into, first, run, height, x, row - line, run, height);
    x += run;
  }
}
