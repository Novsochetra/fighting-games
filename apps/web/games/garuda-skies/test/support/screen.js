import { createMenu } from '../../src/ui/menu.js';
import { createPixels } from '../../src/ui/pixels.js';

const AREA = {
  left: 14,
  top: 12,
  right: 546,
  bottom: 338,
  width: 532,
  height: 326,
  middle: 280,
  isPhone: false,
};

function blankCanvas() {
  const context = {
    createImageData: (width, height) => ({ data: new Uint8ClampedArray(width * height * 4) }),
    putImageData: () => {},
  };

  return { getContext: () => context };
}

// A menu on a sheet of dots that is never shown, to draw a screen on with no browser.
export function headlessMenu() {
  const pixels = createPixels(blankCanvas());
  pixels.resize(560, 350);
  const menu = createMenu({ pixels, cue: () => {} });
  menu.begin({ time: 5, area: AREA, device: 'keys' });

  return menu;
}
