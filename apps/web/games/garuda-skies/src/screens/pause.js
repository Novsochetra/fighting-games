import { drawCard } from '../ui/cards.js';
import { write } from '../ui/lettering.js';
import { PAINT, withOpacity } from '../ui/paint.js';
import { button, hints } from '../ui/widgets.js';

export const pause = {
  focus: 'resume',
  backdrop: 'flight',

  draw(menu, app) {
    const { pixels, area } = menu;
    pixels.box([0, 0, pixels.width, pixels.height], withOpacity(PAINT.ink, 0.55));

    const height = area.isPhone ? 34 : 26;
    const rows = [
      { id: 'resume', label: 'Fly on', onPress: () => app.flights.resume() },
      { id: 'settings', label: 'Settings', onPress: () => app.go('settings') },
      { id: 'help', label: 'How to fly', onPress: () => app.go('help') },
      { id: 'quit', label: 'Leave the flight', cue: 'back', onPress: () => app.flights.quit() },
    ];
    const box = { width: 210, height: 52 + rows.length * (height + 5) };
    box.x = Math.round(area.middle - box.width / 2);
    box.y = Math.round((pixels.height - box.height) / 2);
    drawCard(pixels, box);
    const words = { x: area.middle, align: 'center' };
    write(pixels, 'Paused', { ...words, y: box.y + 12, size: 2, color: PAINT.gold });
    const note = app.room ? 'The match goes on without you' : 'The sky waits';
    write(pixels, note, { ...words, y: box.y + 32, color: PAINT.mist });

    rows.forEach((row, i) =>
      button(menu, {
        ...row,
        x: box.x + 14,
        y: box.y + 46 + i * (height + 5),
        width: box.width - 28,
        height,
      }),
    );
    menu.listen({ back: () => app.flights.resume() });
    hints(menu, { accept: 'Choose', back: 'Fly on' });
  },
};
