// the landscape lock some phones' browsers allow once in full screen
function landscapeLock(screen, lockLandscape) {
  return () => {
    if (lockLandscape() && screen?.orientation?.lock) {
      screen.orientation.lock('landscape').catch(() => {});
    }
  };
}

function exitFrom(document) {
  (document.exitFullscreen || document.webkitExitFullscreen).call(document);
}

// a browser goes full screen only on a click or a key on this computer, never on a gamepad's press
// or a phone pad's: refused, it waits for the player's next one (installFullscreen)
function requester({ root, request, lock, state, refused }) {
  const wait = () => {
    state.waiting = true;
    refused?.();
  };

  return function enter() {
    if (!request) {
      return;
    }

    state.waiting = false;
    try {
      request.call(root, { navigationUI: 'hide' })?.then?.(lock, wait);
    } catch {
      wait();
    }
  };
}

// full screen where the browser has it (Safari on iPhone has none), and the landscape lock;
// `lockLandscape()` says whether to try, as a game played with a keyboard has no reason to
export function createFullscreen({ document, screen, lockLandscape = () => false, refused }) {
  const root = document.documentElement;
  const request = root.requestFullscreen || root.webkitRequestFullscreen;
  const current = () => document.fullscreenElement || document.webkitFullscreenElement;
  const lock = landscapeLock(screen, lockLandscape);
  const state = { waiting: false, answered: false };
  const enter = requester({ root, request, lock, state, refused });

  // the click that answered a wait goes on to the button it fell on, and a Full screen button would
  // take it out of the full screen it has just gone into
  function answerWait() {
    state.answered = true;
    enter();
  }

  function toggle() {
    if (state.answered) {
      state.answered = false;
    } else if (current()) {
      exitFrom(document);
    } else {
      enter();
    }
  }

  return {
    supported: !!request,
    isActive: () => !!current(),
    isWaiting: () => state.waiting,
    enter,
    answerWait,
    settle: () => (state.answered = false),
    toggle,
  };
}

// `changed` hears full screen come and go, by a button, F or the browser's own Escape
export function installFullscreen({ window, document, fullscreen, changed }) {
  document.addEventListener('fullscreenchange', changed);
  document.addEventListener('webkitfullscreenchange', changed);
  const enterIfWaiting = () => fullscreen.isWaiting?.() && fullscreen.answerWait();
  const settle = () => fullscreen.settle?.();

  window.addEventListener('pointerdown', enterIfWaiting, true);
  window.addEventListener('click', settle);
  window.addEventListener('keyup', settle);
  // a press let go with no click to follow (a drag, or a click a part stops) settles once the click
  // that would have followed it had its turn
  window.addEventListener('pointerup', () => window.setTimeout(settle, 0));
  window.addEventListener(
    'keydown',
    (event) => {
      if (event.code === 'KeyF' && !event.repeat && !event.ctrlKey && !event.metaKey) {
        fullscreen.toggle();
      } else {
        enterIfWaiting();
      }
    },
    true,
  );
}
