import {
  createFullscreen as createPageFullscreen,
  installFullscreen as installPageFullscreen,
} from '../../../../../packages/screen/src/fullscreen.js';

function labelOf(fullscreen) {
  if (fullscreen.isActive()) {
    return 'Exit full screen';
  }

  return fullscreen.isWaiting() ? 'Click to go full screen' : 'Full screen';
}

// phones lock to landscape in full screen where the browser allows it, and the menus' full screen
// buttons ([data-fs]) say which way they go, or hide where there is none. Picked with a gamepad or
// a phone pad, the browser waits for a click or a key on this computer, and the button says so
export function createFullscreen({ document, screen, ui }) {
  const fullscreen = createPageFullscreen({
    document,
    screen,
    lockLandscape: ui.isTouchOn,
    refused: () => refreshLabels(),
  });

  function refreshLabels() {
    for (const button of document.querySelectorAll('[data-fs]')) {
      button.hidden = !fullscreen.supported;
      button.textContent = labelOf(fullscreen);
    }
  }

  return { ...fullscreen, refreshLabels };
}

// the page fits itself again once the browser has settled into full screen or out of it
export function installFullscreen({ window, document, fullscreen, layout }) {
  installPageFullscreen({
    window,
    document,
    fullscreen,

    changed: () => {
      fullscreen.refreshLabels();
      window.setTimeout(layout.fit, 60);
    },
  });
}
