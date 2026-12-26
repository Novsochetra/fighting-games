import { installTouchPad } from '../../../../packages/touch-pad/src/install-touch-pad.js';
import { renderPad } from '../../../../packages/touch-pad/src/pad-markup.js';
import { placePad, placesOf } from '../../../../packages/touch-pad/src/pad-place.js';
import { EXPLORER } from '../data/skins/explorer.js';

const ZONE_MARGIN = 24;

// A drag anywhere else on the screen looks round, so the zone is no wider than a thumb's reach. Its
// place is a share of the layer, never measured: a panel hides the layer, which then has no size.
function placeStick(layer, { at, size }) {
  const reach = size / 2 + ZONE_MARGIN;
  const zone = layer.querySelector('.pad-zone');
  zone.style.left = `calc(${at.x * 100}% - ${reach}px)`;
  zone.style.top = `calc(${at.y * 100}% - ${reach}px)`;
  zone.style.width = `${reach * 2}px`;
  zone.style.height = `${reach * 2}px`;

  return { x: reach, y: reach };
}

export function installTouch({ window, layer, press, release, lean }) {
  let rest = { x: 0, y: 0 };
  const pad = installTouchPad(layer, {
    handler: { press, release, lean, steer: () => {} },
    stickMode: () => 'fixed',
    stickRest: () => rest,
  });

  const upright = window.matchMedia('(orientation: portrait)');
  const fit = () => {
    const layout = EXPLORER.layouts[upright.matches ? 'portrait' : 'landscape'];
    renderPad(layer, layout);
    placePad(layer, placesOf(layout), { fromSkin: true });
    rest = placeStick(
      layer,
      layout.items.find(({ kind }) => kind === 'stick'),
    );
    pad.restStick();
  };

  fit();
  upright.addEventListener('change', fit);

  return {
    show: (isShown) => layer.classList.toggle('is-on', isShown),

    label(id, text) {
      pad.control(id).textContent = text;
    },
  };
}
