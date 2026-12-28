import { isCenterCard, isHeroCard, isShareKeys } from './menu-items.js';

// a side hero card turns the carousel only when clicked, or it would slide out from under the mouse;
// sharing the keyboard lies where the click on Play left the mouse, and must not take the pick from
// Start
function hoverSelects(item) {
  return item && !isShareKeys(item) && (!isHeroCard(item) || isCenterCard(item));
}

// clicks and mouse hover on the menus, and the panels' own buttons; the mouse coming onto an item
// ticks as the arrow keys do
export function installMenuEvents({ document, menus, act, ui, panels, audio }) {
  const root = document.getElementById('menus');
  root.addEventListener('click', (event) => {
    const button = event.target.closest('[data-act]');
    if (button) {
      act(button.dataset.act);
    }
  });
  root.addEventListener('pointermove', (event) => {
    if (event.pointerType !== 'mouse') {
      return;
    }

    const items = menus.items();
    const index = items.findIndex((item) => item.contains(event.target));
    if (hoverSelects(items[index]) && index !== menus.state.selected) {
      menus.state.selected = index;
      ui.noteInput('mouse');
      menus.highlight(false);
      items[index].classList.add('sel');
      audio.sfx('ui');
    }
  });
  document.getElementById('m-help').addEventListener('click', (event) => {
    const button = event.target.closest('button');
    if (button) {
      panels.help.pick(button);
    }
  });
}
