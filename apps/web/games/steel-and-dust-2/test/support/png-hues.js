// the colours a picture paints with, as hues, for the art rules: no plum, no emerald
export function paintedHues(image) {
  const colours = new Map();
  for (let y = 0; y < image.height; y++) {
    for (let x = 0; x < image.width; x++) {
      if (image.alpha(x, y) > 0) {
        colours.set(image.colorKey(x, y), image.rgb(x, y));
      }
    }
  }

  return [...colours.values()].map(hueOf);
}

function hueOf([red, green, blue]) {
  const most = Math.max(red, green, blue);
  const span = most - Math.min(red, green, blue);
  const offsets = { [blue]: 4 + (red - green) / span, [green]: 2 + (blue - red) / span };
  const sixth = offsets[most] ?? ((green - blue) / span + 6) % 6;

  return { hue: span ? sixth * 60 : 0, saturation: most ? span / most : 0, value: most / 255 };
}

export const isPlum = ({ hue, saturation, value }) =>
  hue >= 255 && hue <= 345 && saturation > 0.18 && value > 0.12;

export const isEmerald = ({ hue, saturation, value }) =>
  hue >= 130 && hue <= 162 && saturation > 0.6 && value > 0.45;
