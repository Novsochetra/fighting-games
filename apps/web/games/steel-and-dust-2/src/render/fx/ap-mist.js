import { AP_COLORS } from '../../art/ap-colors.js';
import { isBroken } from '../../sim/hazards/fences.js';
import { drawGlow } from '../scene/lure-stamps.js';

const COMES = 60;
// two rows of low banks (bm_fx_ap_mist.py): `floor` is the row of the picture that lies on the court,
// `pace` how far it slides in a tick
const BANKS = [
  { name: 'ap-mist-far', floor: 20, pace: -0.07 },
  { name: 'ap-mist-near', floor: 10, pace: 0.13 },
];
const SHEET = { height: 34, floor: 21 };
// half of it is gone where thorns stand, so they are always to be seen, and it takes her light round her
const THIN = { width: 96, height: 60, power: 0.6, alpha: 0.6, blend: 'destination-out' };
const LIT = { width: 150, height: 64, power: 0.7, alpha: 0.75, blend: 'source-atop' };
// the mist is put together on a canvas of its own, one a view
const sheets = new WeakMap();

export const thickness = ({ time, leaves }) => Math.min(1, time / COMES) * (leaves ?? 1);

// where to lay a picture so wide, side by side with itself, to cover the court once it has slid so far
export function laidAt(slid, wide, court) {
  const first = Math.round(((slid % wide) + wide) % wide) - wide;
  const count = Math.ceil((court - first) / wide);

  return Array.from({ length: count }, (_, i) => first + i * wide);
}

function sheetOf(stamps, width) {
  const canvas = sheets.get(stamps) ?? stamps.createCanvas(width, SHEET.height);
  canvas.width = width;
  sheets.set(stamps, canvas);

  return { canvas, context: canvas.getContext('2d') };
}

// the banks of the mist over so much of the court, on a sheet whose row `floor` lies on the road
export function layBanks(context, { time, left, right, floor: road = SHEET.floor }, fx) {
  for (const { name, floor, pace } of BANKS) {
    const { image, ready } = fx?.[name] ?? {};
    if (ready) {
      const top = road - floor;
      const places = laidAt(time * pace, image.width, right - left);
      places.forEach((x) => context.drawImage(image, x, top));
    }
  }
}

function shapeRound(painter, { left, owner }, fences) {
  const ramp = [AP_COLORS.mote];
  const y = SHEET.floor - 6;
  for (const { x } of fences.filter((fence) => !isBroken(fence))) {
    drawGlow(painter, { ...THIN, name: 'ap-mist-thin', ramp, x: x - left, y });
  }

  if (owner) {
    drawGlow(painter, { ...LIT, name: 'ap-mist-lit', ramp, x: owner.x - left, y });
  }
}

// the mist that comes up over the court when she is half beaten, to a hero's shins
export function drawApMist(painter, mist, { fx, fences }) {
  if (!painter.stamps) {
    return;
  }

  const { canvas, context } = sheetOf(painter.stamps, Math.round(mist.right - mist.left));
  layBanks(context, mist, fx);
  shapeRound({ ...painter, context }, mist, fences);

  painter.context.globalAlpha = thickness(mist);
  painter.context.drawImage(canvas, mist.left, Math.round(mist.y) - SHEET.floor);
  painter.context.globalAlpha = 1;
}
