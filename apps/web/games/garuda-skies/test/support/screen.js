import { areaOf } from '../../src/app/area.js';
import { createMenu } from '../../src/ui/menu.js';
import { createPixels } from '../../src/ui/pixels.js';

const DESK = { width: 560, height: 350, isPhone: false };
const NO_NOTCH = { left: 0, top: 0, right: 0, bottom: 0 };

function blankCanvas() {
  const context = {
    createImageData: (width, height) => ({ data: new Uint8ClampedArray(width * height * 4) }),
    putImageData: () => {},
  };

  return { getContext: () => context };
}

// A menu on a sheet of dots that is never shown, to draw a screen on with no browser.
export function headlessMenu({ width, height, isPhone } = DESK) {
  const pixels = createPixels(blankCanvas());
  pixels.resize(width, height);
  const menu = createMenu({ pixels, cue: () => {} });
  const area = areaOf({ wide: width, tall: height, ratio: 1, dot: 1, isPhone, safe: NO_NOTCH });
  menu.begin({ time: 5, area, device: isPhone ? 'touch' : 'keys' });

  return menu;
}
