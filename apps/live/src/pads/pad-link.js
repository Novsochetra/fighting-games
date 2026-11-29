import qrcode from 'qrcode-generator';

const PAD_PATH = /^\/[\w\-./]{0,120}$/;

export const isPadPath = (path) =>
  typeof path === 'string' && PAD_PATH.test(path) && !path.includes('..') && !path.includes('//');

// The link is made of the game's own address (an origin the service allows) and its pad page, so a
// code the service prints never sends a phone to another site
export function padLink({ origin, padPath, code }) {
  const link = new URL(padPath, origin);
  link.searchParams.set('code', code);

  return link.href;
}

// An image, never markup, so the game shows it in an <img> and nothing in it can run
export function qrImageOf(link) {
  const qr = qrcode(0, 'M');
  qr.addData(link);
  qr.make();
  const svg = qr.createSvgTag({ cellSize: 4, margin: 4, scalable: true });

  return `data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}`;
}
