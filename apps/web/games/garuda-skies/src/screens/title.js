import { drawMeter } from '../ui/cards.js';
import { write } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';
import { drawPicture } from '../ui/pictures.js';
import { drawLogo } from './logo.js';

const LOGO_SIZES = { desk: 7, phone: 5, upright: 7 };
const START_WORDS = { touch: 'Tap to start', pad: 'Press A to start', mouse: 'Press any key' };

function logoSize({ isPhone, isUpright }) {
  if (isUpright) {
    return LOGO_SIZES.upright;
  }

  return isPhone ? LOGO_SIZES.phone : LOGO_SIZES.desk;
}

function drawBuilding(menu, app) {
  const { pixels, area } = menu;
  const y = area.bottom - 34;
  const place = { x: area.middle, y, align: 'center' };
  write(pixels, 'Drawing the world', { ...place, color: PAINT.bone, edge: PAINT.ink });
  const share = app.worlds.progress;
  drawMeter(pixels, { x: area.middle - 70, y: y + 13, width: 140, share, color: PAINT.orange });
}

function listenForStart(menu, app) {
  const { width, height } = menu.pixels;
  const start = () => app.go('mode');
  menu.spot({ id: 'start', x: 0, y: 0, width, height, onPress: start });
  menu.listen({
    back: () => app.leave(),

    type: (key) => {
      if (key === 'Escape') {
        return false;
      }

      menu.cue('confirm');
      start();

      return true;
    },
  });
}

export const title = {
  focus: 'start',
  backdrop: 'attract',

  draw(menu, app) {
    const { pixels, area } = menu;
    const isReady = app.worlds.current !== null;
    const picture = app.pictures.get(app.mapId());
    if (!isReady && picture) {
      drawPicture(pixels, picture, [0, 0, pixels.width, pixels.height]);
    }

    drawLogo(pixels, {
      x: area.middle,
      y: area.top + area.height * 0.13,
      size: logoSize(area),
    });
    if (!isReady) {
      drawBuilding(menu, app);
      return;
    }

    listenForStart(menu, app);
    if (menu.time % 1.1 < 0.75) {
      const words = START_WORDS[menu.device] ?? START_WORDS.mouse;
      const place = { x: area.middle, y: area.bottom - 34, size: 2, align: 'center' };
      write(pixels, words, { ...place, color: PAINT.bone, edge: PAINT.ink, edgeSize: 1 });
    }
  },
};
