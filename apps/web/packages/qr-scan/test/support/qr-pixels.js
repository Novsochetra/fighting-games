import qrcode from 'qrcode-generator';

const DARK = 0;
const LIGHT = 255;

// the RGBA pixels of a QR code as the live service draws one (type fitted to the text, level M,
// four light modules round it), each module `scale` pixels wide
export function qrPixels(text, scale = 6) {
  const qr = qrcode(0, 'M');
  qr.addData(text);
  qr.make();

  const modules = qr.getModuleCount() + 8;
  const size = modules * scale;
  const data = new Uint8ClampedArray(size * size * 4).fill(LIGHT);

  for (let y = 0; y < size; y += 1) {
    for (let x = 0; x < size; x += 1) {
      const row = Math.floor(y / scale) - 4;
      const column = Math.floor(x / scale) - 4;
      const inside = row >= 0 && column >= 0 && row < modules - 8 && column < modules - 8;
      const at = (y * size + x) * 4;
      data.fill(inside && qr.isDark(row, column) ? DARK : LIGHT, at, at + 3);
    }
  }

  return { data, width: size, height: size };
}
