import { INTERFACE_COLORS } from '../art/interface.js';

const channel = (code, at) => parseInt(code.slice(at, at + 2), 16);

export const packRgb = ([red, green, blue], opacity = 255) =>
  ((opacity << 24) | (blue << 16) | (green << 8) | red) >>> 0;

export const packCode = (code) => packRgb([channel(code, 1), channel(code, 3), channel(code, 5)]);

export const PAINT = Object.fromEntries(
  Object.entries(INTERFACE_COLORS).map(([name, code]) => [name, packCode(code)]),
);

export const withOpacity = (color, opacity) =>
  (((Math.round(opacity * 255) << 24) >>> 0) | (color & 0xffffff)) >>> 0;
