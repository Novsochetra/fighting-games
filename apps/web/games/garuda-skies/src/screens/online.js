import { drawCard } from '../ui/cards.js';
import { writeLines } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';
import { heading } from '../ui/heading.js';
import { button, hints } from '../ui/widgets.js';

const ROWS = [
  { id: 'quick', label: 'Quick match', note: 'Drop into an open sky' },
  { id: 'make', label: 'Make a room', note: 'Get a code for your friends' },
  { id: 'join', label: 'Join with a code', note: 'A friend gave you one' },
];

const widthFor = ({ width, isUpright }) => (isUpright ? width : Math.min(300, width * 0.6));

export const online = {
  focus: 'quick',
  backdrop: 'attract',

  draw(menu, app) {
    const { area } = menu;
    const top = heading(menu, 'Fly online', { onBack: () => app.go('mode') });
    const height = 40;
    const width = widthFor(area);
    const actions = {
      quick: () => app.keeper.join({ role: 'quick' }),
      make: () => app.keeper.join({ role: 'make' }),
      join: () => app.go('code'),
    };

    ROWS.forEach(({ id, label, note }, i) => {
      const y = top + 12 + i * (height + 7);
      const box = { id, x: area.left, y, width, height };
      button(menu, { ...box, label, note, size: 2, onPress: actions[id] });
    });

    drawCallsign(menu, app, top + 12 + ROWS.length * (height + 7) + 4);
    drawError(menu, app.keeper.error);
    menu.listen({ back: () => app.go('mode') });
    hints(menu, { accept: 'Choose', back: 'Back' });
  },
};

function drawCallsign(menu, app, y) {
  const { area } = menu;
  const height = area.isPhone ? 28 : 20;
  const width = widthFor(area);
  const call = { id: 'name', x: area.left, y, width, height, cue: 'step' };
  const onPress = () => app.choices.newCallsign();
  button(menu, { ...call, label: 'Your callsign', value: app.settings.name, onPress });
}

function drawError({ area, pixels }, error) {
  if (!error) {
    return;
  }

  const box = { x: area.right - 190, y: area.bottom - 58, width: 190, height: 40 };
  drawCard(pixels, { ...box, line: PAINT.red, grid: false });

  const words = { x: box.x + 10, y: box.y + 9, width: 170, color: PAINT.bone };
  writeLines(pixels, error, words);
}
