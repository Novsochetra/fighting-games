import { VIEW_WIDTH } from '../../config.js';
import { drawLights } from '../scene/scene-lights.js';
import { isDrawable } from './ride-art.js';

// a flame is out once the water stands this far over the top of its picture
const WICK = 6;
// what a flame leaves on the water as it goes out changes with every so many rows it sinks
const HISS_ROWS = 9;

// the row of the screen the water lies at in a shaft that fills (`water`: { from, to }), or none
export function waterRow({ water } = {}, progress) {
  return water ? Math.round(water.from + (water.to - water.from) * progress) : null;
}

export const isDry = (row, { water = null }) => water === null || row < water;

const headOf = ({ scroll, shaftHeight }) => scroll - shaftHeight;

// a fall that breaks loose at a tick of the ride (`bursts`) comes down so many rows a tick
const FALLS = 9;

const frontOf = ({ bursts, row }, layout) =>
  bursts === undefined ? Infinity : headOf(layout) + row + (layout.time - bursts) * FALLS;

function pictureOf(layer, { tick = 0 }) {
  const pictures = [layer.picture, ...layer.frames.slice(1)].filter(isDrawable);

  return pictures[Math.floor(tick / (layer.period ?? 8)) % pictures.length].image;
}

function between(context, top, bottom, draw) {
  context.save();
  context.beginPath();
  context.rect(0, top, VIEW_WIDTH, Math.max(0, bottom - top));
  context.clip();
  draw();
  context.restore();
}

const drawOnWall = (context, layer, layout) =>
  context.drawImage(pictureOf(layer, layout), layer.x, headOf(layout) + layer.row);

const DRAW = {
  // runs down from its slot as far as the water has come up, or to a ledge `rows` under the slot, its
  // picture as often under itself as that takes
  pours: (context, layer, layout) => {
    const top = headOf(layout) + layer.row;
    const foot = Math.min(layout.water, top + (layer.rows ?? Infinity), frontOf(layer, layout));
    const image = pictureOf(layer, layout);
    between(context, 0, foot, () => {
      for (let row = top; row < foot; row += image.height) {
        context.drawImage(image, layer.x, row);
      }
    });
  },

  // white water where a fall comes in, once it is down there and for as long as its slot stands out
  lands: (context, layer, layout) => {
    const falls = layout.water - headOf(layout) - layer.row;
    if (falls > 4 && frontOf(layer, layout) >= layout.water) {
      context.drawImage(pictureOf(layer, layout), layer.x, layout.water - layer.line);
    }
  },

  // what goes out once the water is over it: a flame, or the spray on a ledge, which has no light
  burns: (context, layer, layout) => {
    const top = headOf(layout) + layer.row;
    if (isDry(top + WICK, layout)) {
      drawOnWall(context, layer, layout);
      const lights = (layer.lights ?? []).map(([x, row]) => [x, row + top]);
      drawLights(context, { halo: layout.halo, lights, x: layer.x, tick: layout.tick });
    }
  },

  hisses: (context, layer, layout) => {
    const sunk = headOf(layout) + layer.row + WICK - layout.water;
    const look = layer.frames[Math.floor(sunk / HISS_ROWS)];
    if (sunk >= 0 && isDrawable(look)) {
      context.drawImage(look.image, layer.x, layout.water - layer.line);
    }
  },
};

// a layer that has to do with the water that fills the shaft (`wet`) hangs on the wall by its `row`,
// or on the water by the row of its own picture that is the `line`
export function drawWetLayer(context, { layer, layout }) {
  if (layout.water !== null && isDrawable(layer.picture)) {
    DRAW[layer.wet](context, layer, layout);
  }
}
