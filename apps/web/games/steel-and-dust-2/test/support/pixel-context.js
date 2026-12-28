import { blendPixel, clearsRound } from './pixel-blends.js';

const EMPTY = { over: [0, 0, 0], cover: 0 };
const START = { move: [0, 0], scale: [1, 1], clip: null };
const LOOK = ['globalAlpha', 'globalCompositeOperation', 'fillStyle'];

const channelsOf = (hex) => [1, 3, 5].map((at) => parseInt(hex.slice(at, at + 2), 16));

export class PixelContext {
  constructor(canvas) {
    this.canvas = canvas;
    this.globalAlpha = 1;
    this.globalCompositeOperation = 'source-over';
    this.fillStyle = '#000000';
    this.place = START;
    this.saved = [];
    this.path = null;
  }

  save() {
    this.saved.push([this.place, ...LOOK.map((name) => this[name])]);
  }

  restore() {
    const [place, ...look] = this.saved.pop() ?? [this.place, ...LOOK.map((name) => this[name])];
    this.place = place;
    LOOK.forEach((name, i) => (this[name] = look[i]));
  }

  setTransform(...matrix) {
    const [scaleX, , , scaleY, moveX, moveY] = matrix;
    this.place = { ...this.place, scale: [scaleX, scaleY], move: [moveX, moveY] };
  }

  translate(x, y) {
    const { scale, move } = this.place;
    this.place = { ...this.place, move: [move[0] + x * scale[0], move[1] + y * scale[1]] };
  }

  scale(x, y) {
    const { scale } = this.place;
    this.place = { ...this.place, scale: [scale[0] * x, scale[1] * y] };
  }

  // [left, right, top, bottom] on the canvas, right or bottom first where the picture is turned over
  boxOf([x, y, width, height]) {
    const { scale, move } = this.place;
    const across = [x, x + width].map((edge) => edge * scale[0] + move[0]);
    const down = [y, y + height].map((edge) => edge * scale[1] + move[1]);

    return [...across, ...down];
  }

  beginPath() {
    this.path = null;
  }

  rect(...box) {
    const [left, right, top, bottom] = this.boxOf(box);
    this.path = [left, right, top, bottom].map(Math.round);
  }

  clip() {
    const [left, right, top, bottom] = this.path;
    const [from, to, high, low] = this.place.clip ?? [0, this.canvas.width, 0, this.canvas.height];
    const across = [Math.max(from, left), Math.min(to, right)];
    const clip = [...across, Math.max(high, top), Math.min(low, bottom)];
    this.place = { ...this.place, clip };
  }

  fillRect(...box) {
    const fill = { over: channelsOf(this.fillStyle), cover: this.globalAlpha };
    this.paint(box, () => fill);
  }

  clearRect(...box) {
    const kept = [this.globalAlpha, this.globalCompositeOperation];
    Object.assign(this, { globalAlpha: 1, globalCompositeOperation: 'destination-out' });
    this.paint(box, () => ({ over: [0, 0, 0], cover: 1 }));
    [this.globalAlpha, this.globalCompositeOperation] = kept;
  }

  drawImage(image, ...args) {
    const { width, height, data } = image;
    const source = args.length === 8 ? args.slice(0, 4) : [0, 0, width, height];
    const box = args.length === 2 ? [...args, width, height] : args.slice(args.length - 4);
    const pixel = { over: [0, 0, 0], cover: 0 };
    this.paint(box, (across, down) => {
      const x = Math.floor(source[0] + across * source[2]);
      const y = Math.floor(source[1] + down * source[3]);
      const at = (y * width + x) * 4;
      const inside = x >= 0 && y >= 0 && x < width && y < height;
      pixel.over = inside ? data.subarray(at, at + 3) : [0, 0, 0];
      pixel.cover = inside ? data[at + 3] * this.globalAlpha : 0;

      return pixel;
    });
  }

  // the part of a box on the canvas and inside the clip, or, for a blend that clears round it, all of the clip
  reachOf([left, right, top, bottom]) {
    const { width, height } = this.canvas;
    const clip = this.place.clip ?? [0, width, 0, height];
    if (clearsRound(this.globalCompositeOperation)) {
      return clip;
    }

    const across = [Math.max(clip[0], left), Math.min(clip[1], right)];

    return [...across, Math.max(clip[2], top), Math.min(clip[3], bottom)];
  }

  // every pixel whose middle lies in the box takes what `pixelAt` gives for its share across and down
  paint(box, pixelAt) {
    const { width, data } = this.canvas;
    const [fromX, toX, fromY, toY] = this.boxOf(box);
    const own = [
      Math.min(fromX, toX),
      Math.max(fromX, toX),
      Math.min(fromY, toY),
      Math.max(fromY, toY),
    ];
    const [left, right, top, bottom] = own.map(Math.round);
    const [x0, x1, y0, y1] = this.reachOf([left, right, top, bottom]);
    const blend = blendPixel(this.globalCompositeOperation);
    for (let y = y0; y < y1; y++) {
      const down = (y + 0.5 - fromY) / (toY - fromY);
      for (let x = x0; x < x1; x++) {
        const inside = x >= left && x < right && y >= top && y < bottom;
        const pixel = inside ? pixelAt((x + 0.5 - fromX) / (toX - fromX), down) : EMPTY;
        blend(data, (y * width + x) * 4, pixel);
      }
    }
  }
}
