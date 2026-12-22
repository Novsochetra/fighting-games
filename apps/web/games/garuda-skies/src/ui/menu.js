import { nearestSpot, spotAt } from './nearest-spot.js';

const DRAG_START = 9;

function pressSpot(menu, spot) {
  menu.pressed = { id: spot.id, at: menu.time };
  if (spot.locked) {
    menu.shaken = { id: spot.id, at: menu.time };
    menu.cue('locked');
    return;
  }

  if (spot.onPress) {
    menu.cue(spot.cue ?? 'confirm');
    spot.onPress();
  }
}

function focusSpot(menu, spot) {
  if (spot && spot.id !== menu.focus) {
    menu.focus = spot.id;
    menu.cue('move');
    spot.onFocus?.();
  }
}

const focused = (menu) => menu.spots.find(({ id }) => id === menu.focus) ?? menu.spots[0];

function go(menu, way) {
  const from = focused(menu);
  if (!from) {
    return;
  }

  if (way.x && from.onStep) {
    menu.cue('step');
    from.onStep(way.x);
    return;
  }

  focusSpot(menu, nearestSpot(menu.spots, from, way));
}

function drag(menu, event) {
  const { grip } = menu;
  if (!grip.isDrag && Math.abs(event.x - grip.startX) < DRAG_START) {
    return;
  }

  const shift = event.x - grip.x;
  Object.assign(grip, { isDrag: true, x: event.x });
  menu.hears.drag?.(shift);
}

function release(menu, event) {
  const { grip } = menu;
  menu.grip = null;
  if (!grip) {
    return;
  }

  if (grip.isDrag) {
    menu.hears.swipe?.(event.x - grip.startX);
    return;
  }

  const spot = spotAt(menu.spots, event, grip.finger ? 5 : 0);
  if (spot && spot.id === grip.spot) {
    (spot.onPoint ?? pressSpot.bind(null, menu, spot))(event);
  }
}

const RESPONSES = {
  go,
  accept: (menu) => focused(menu) && pressSpot(menu, focused(menu)),
  back: (menu) => menu.hears.back?.(),
  cycle: (menu, { by }) => menu.hears.cycle?.(by),

  move: (menu, event) => {
    if (menu.grip) {
      drag(menu, event);
    } else {
      focusSpot(menu, spotAt(menu.spots, event));
    }
  },

  press: (menu, event) => {
    const spot = spotAt(menu.spots, event, event.finger ? 5 : 0);
    focusSpot(menu, spot);
    menu.grip = { spot: spot?.id, startX: event.x, x: event.x, finger: event.finger };
  },

  release,
};

// Every screen draws itself anew each frame and says where its buttons are as it goes; what the
// player does next is answered by the buttons of the frame they saw.
export function createMenu({ pixels, cue }) {
  const menu = {
    pixels,
    cue,
    area: null,
    device: 'mouse',
    time: 0,
    enteredAt: 0,
    spots: [],
    hears: {},
    focus: null,
    grip: null,
    pressed: null,
    shaken: null,
  };

  return Object.assign(menu, {
    hear: (event) => {
      if (!event.code || !menu.hears.type?.(event.code)) {
        RESPONSES[event.type]?.(menu, event);
      }
    },

    begin: ({ time, area, device }) =>
      Object.assign(menu, { time, area, device, spots: [], hears: {} }),

    // A new screen: its first button holds the focus, and old buttons must not hear anything more.
    enter: (focus) =>
      Object.assign(menu, { focus, spots: [], hears: {}, grip: null, enteredAt: menu.time }),

    listen: (hears) => Object.assign(menu.hears, hears),

    spot: (spot) => {
      menu.spots.push(spot);
      menu.focus ??= spot.id;
      const sinceShake = menu.shaken?.id === spot.id ? menu.time - menu.shaken.at : 1;
      const isHeld = menu.grip?.spot === spot.id && !menu.grip.isDrag;

      return {
        isFocused: menu.focus === spot.id,
        isDown: isHeld || (menu.pressed?.id === spot.id && menu.time - menu.pressed.at < 0.07),
        shake: sinceShake < 0.25 ? Math.round(Math.sin(sinceShake * 70) * 2) : 0,
      };
    },
  });
}
