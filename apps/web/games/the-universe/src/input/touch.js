import { installTouchPad } from '../../../../packages/touch-pad/src/install-touch-pad.js';
import { renderPad } from '../../../../packages/touch-pad/src/pad-markup.js';
import { placePad, placesOf } from '../../../../packages/touch-pad/src/pad-place.js';
import { EXPLORER } from '../data/skins/explorer.js';

const ZONE_MARGIN = 24;

const layoutFor = ({ innerWidth, innerHeight }) =>
  EXPLORER.layouts[innerHeight > innerWidth ? 'portrait' : 'landscape'];

// A drag anywhere else on the screen looks round, so the zone is no wider than a thumb's reach.
function placeStick(layer, { at, size }) {
  const reach = size / 2 + ZONE_MARGIN;
  const zone = layer.querySelector('.pad-zone');
  zone.style.left = `${at.x * layer.clientWidth - reach}px`;
  zone.style.top = `${at.y * layer.clientHeight - reach}px`;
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

  const fit = () => {
    const layout = layoutFor(window);
    renderPad(layer, layout);
    placePad(layer, placesOf(layout), { fromSkin: true });
    rest = placeStick(
      layer,
      layout.items.find(({ kind }) => kind === 'stick'),
    );
    pad.restStick();
  };

  fit();
  window.addEventListener('resize', fit);

  return {
    show: (isShown) => layer.classList.toggle('is-on', isShown),

    label(id, text) {
      pad.control(id).textContent = text;
    },
  };
}
