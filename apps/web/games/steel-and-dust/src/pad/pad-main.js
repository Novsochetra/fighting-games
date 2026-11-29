import { codeOf, installPhonePage } from '../../../../packages/phone-pad/src/phone-page.js';
import { PHONE_PAD } from '../data/skins/phone.js';
import { GAME_ID } from '../online/board-api.js';
import { LIVE_SERVICE_URL } from '../online/live-service.js';
import { phoneStatusWords } from './pad-words.js';

const { document } = window;
const status = document.getElementById('padStatus');
const again = document.getElementById('padAgain');

function showState(state) {
  status.textContent = phoneStatusWords(state);
  status.dataset.status = state.status;
  status.dataset.way = state.way;
  again.hidden = state.status !== 'closed';
}

if (codeOf(window.location)) {
  again.href = window.location.href;
  installPhonePage({
    window,
    layer: document.getElementById('padLayer'),
    skin: PHONE_PAD,
    game: GAME_ID,
    productionUrl: LIVE_SERVICE_URL,
    onChange: showState,
  });
} else {
  status.textContent = 'Phone pad';
  document.getElementById('padJoin').hidden = false;
}
