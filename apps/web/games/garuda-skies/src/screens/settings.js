import { SETTING_TABS } from '../data/settings.js';
import { heading } from '../ui/heading.js';
import { button, chooser, hints } from '../ui/widgets.js';

const PICTURE_TAB = SETTING_TABS.findIndex(({ name }) => name === 'Picture');

export const settings = {
  focus: 'tab0',
  backdrop: 'attract',

  draw(menu, app) {
    const { area } = menu;
    const top = heading(menu, 'Settings');
    const height = area.isPhone ? 34 : 24;
    const width = Math.min(360, area.width);
    const tab = app.choices.tab;
    const wide = Math.floor((width - 12) / SETTING_TABS.length);
    const open = (i) => {
      app.choices.tab = i;
    };

    SETTING_TABS.forEach(({ name }, i) => {
      const x = area.left + i * (wide + 6);
      const label = i === tab ? `· ${name} ·` : name;
      const box = { id: `tab${i}`, x, y: top + 6, width: wide, height };
      button(menu, { ...box, label, align: 'center', cue: 'step', onPress: () => open(i) });
    });

    const { rows } = SETTING_TABS[tab];
    rows.forEach(({ id, label, show, step }, i) =>
      chooser(menu, {
        id,
        label,
        value: show(app.settings),
        wide: Math.min(120, Math.floor(width * 0.42)),
        x: area.left,
        y: top + 6 + (i + 1) * (height + 5) + 3,
        width,
        height,
        onStep: (by) => app.change(step(app.settings, by)),
      }),
    );

    if (tab === PICTURE_TAB) {
      drawFullscreen(menu, app, { y: top + 6 + (rows.length + 1) * (height + 5) + 3, height });
    }

    drawBack(menu, app, height);

    const turn = (by) => open((tab + by + SETTING_TABS.length) % SETTING_TABS.length);
    menu.listen({ back: () => app.goBack(), cycle: turn });
    hints(menu, { move: 'Change', cycle: 'Tab', back: 'Back' });
  },
};

function drawFullscreen(menu, { fullscreen }, { y, height }) {
  if (!fullscreen.supported) {
    return;
  }

  const { area } = menu;
  button(menu, {
    id: 'full',
    label: fullscreen.isActive() ? 'Leave full screen' : 'Full screen',
    x: area.left,
    y,
    width: Math.min(360, area.width),
    height,
    onPress: () => fullscreen.toggle(),
  });
}

function drawBack(menu, app, height) {
  const { area } = menu;
  button(menu, {
    id: 'back',
    label: 'Back',
    x: area.right - 90,
    y: area.bottom - height - (area.isPhone ? 0 : 16),
    width: 90,
    height,
    align: 'center',
    cue: 'back',
    onPress: () => app.goBack(),
  });
}
