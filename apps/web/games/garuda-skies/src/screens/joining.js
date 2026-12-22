import { widthOf, write } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';
import { drawSilhouette } from '../ui/silhouette.js';
import { AIRCRAFT } from '../data/aircraft.js';
import { button } from '../ui/widgets.js';

const wordsFor = ({ room, worlds }) => {
  if (!room?.now) {
    return 'Calling the tower';
  }

  return `Drawing the world  ${Math.floor(worlds.progress * 100)}%`;
};

export const joining = {
  focus: 'cancel',
  backdrop: 'attract',

  draw(menu, app) {
    const { pixels, area } = menu;
    const words = wordsFor(app);
    const y = Math.round(pixels.height / 2) - 20;
    const place = { x: area.middle, y, size: 2, align: 'center' };
    write(pixels, words, { ...place, color: PAINT.bone, edge: PAINT.ink });

    const half = Math.round(widthOf(words, { size: 2 }) / 2);
    const share = (menu.time * 0.6) % 1;
    for (let i = 0; i <= 20; i++) {
      const color = i / 20 < share ? PAINT.orange : PAINT.slate;
      pixels.box([area.middle - half + (i / 20) * half * 2, y + 34, 3, 2], color);
    }

    const { id } = AIRCRAFT[app.settings.look];
    const x = Math.round(area.middle - half + share * half * 2) - 9;
    drawSilhouette(pixels, id, { x, y: y + 24, size: 20, color: PAINT.orange });

    const box = { id: 'cancel', x: area.middle - 50, y: area.bottom - 46, width: 100, height: 28 };
    const onPress = () => app.keeper.quit();
    button(menu, { ...box, label: 'Cancel', align: 'center', cue: 'back', onPress });
    menu.listen({ back: onPress });
  },
};
