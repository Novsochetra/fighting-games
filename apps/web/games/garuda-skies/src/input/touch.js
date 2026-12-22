import { installTouchPad } from '../../../../packages/touch-pad/src/install-touch-pad.js';
import { renderPad } from '../../../../packages/touch-pad/src/pad-markup.js';
import { placePad, placesOf } from '../../../../packages/touch-pad/src/pad-place.js';
import {
  customStickPlace,
  placeStickZone,
} from '../../../../packages/touch-pad/src/stick-place.js';
import { FLIGHT_STICK } from '../data/skins/flight-stick.js';

const LAYOUT = FLIGHT_STICK.layouts.landscape;

function placeStick(layer) {
  const { at, size: base } = LAYOUT.items.find(({ kind }) => kind === 'stick');
  const size = { width: layer.clientWidth, height: layer.clientHeight };
  const { zone, rest } = customStickPlace({ stick: at, layer: size, radius: base / 2 });
  placeStickZone(layer.querySelector('.pad-zone'), zone);

  return rest;
}

const handlerFor = (controls) => ({
  press: (input) => {
    if (input === 'burner') {
      controls.burn(true);
    } else {
      controls.act(input, 'touch');
    }
  },

  release: (input) => {
    if (input === 'burner') {
      controls.burn(false);
    }
  },

  steer: () => {},
  lean: (x, y) => controls.lean(x, y),
});

// The pad stands only once a finger has touched the screen: a player with a mouse never sees it.
export function installTouch({ window, layer, controls }) {
  let rest = { x: 0, y: 0 };
  let isFlying = false;
  const pad = installTouchPad(layer, {
    handler: handlerFor(controls),
    stickMode: () => 'float',
    stickRest: () => rest,
  });

  const show = () => layer.classList.toggle('is-on', isFlying && controls.device === 'touch');

  const fit = () => {
    renderPad(layer, LAYOUT);
    placePad(layer, placesOf(LAYOUT), { fromSkin: true });
    rest = placeStick(layer);
    pad.restStick();
  };

  fit();
  window.addEventListener('resize', fit);

  return {
    show(next) {
      isFlying = next;
      show();
      pad.restStick();
    },
  };
}
