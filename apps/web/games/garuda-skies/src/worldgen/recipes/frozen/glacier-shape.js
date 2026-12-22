import { mix, smooth } from '../../../lib/scalar.js';
import { fractal, noise } from '../../noise.js';
import { glacier } from './courses.js';

export const FRONT = 420;

export function glacierTop(along, side) {
  const climb = Math.max(0, along - FRONT * 0.6);

  return 66 + climb * 0.1 + climb * climb * 0.000028 + Math.max(0, 1 - side * side) * 20;
}

// Whole numbers are the cracks.
export function crevasse({ mapX, mapY }, along, side) {
  const waver = noise(mapX * 64, mapY * 64, 64, 57) * 0.7;

  return (along + side * side * 130) / 44 + waver;
}

export const crackedness = ({ mapX, mapY }, along) =>
  Math.max(
    1 - smooth(500, 1300, along),
    smooth(-0.06, 0.14, fractal(mapX, mapY, { period: 13, octaves: 2, salt: 503 })) * 0.7,
  );

function iceTop(spot) {
  const along = glacier('along', spot.mapX, spot.mapY);
  const side = glacier('side', spot.mapX, spot.mapY);
  const top = Math.min(glacierTop(along, side), spot.height + 25);

  const crack = crevasse(spot, along, side);
  const gape = Math.abs(crack - Math.floor(crack) - 0.5) * 2;

  return top - smooth(0.62, 1, gape) * 13 * crackedness(spot, along);
}

const calved = ({ mapX, mapY }) =>
  Math.abs(noise(mapX * 150, mapY * 150, 150, 83)) * 60 +
  Math.abs(noise(mapX * 300, mapY * 300, 300, 89)) * 26;

export function underIce(spot, rough) {
  const { mapX, mapY, height } = spot;
  const gap = glacier('gap', mapX, mapY);
  if (gap > 260) {
    return rough;
  }

  if (height < 44 && gap < 0) {
    return height - calved(spot);
  }

  const top = iceTop(spot);
  if (gap < 0) {
    return top;
  }

  return Math.min(rough, mix(top - 9, top + 60, smooth(0, 60, gap)) + gap * 1.1);
}
