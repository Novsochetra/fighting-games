import { createPhoneHost } from '../../../../packages/phone-pad/src/phone-host.js';
import { GAME_ID } from './board-api.js';
import { LIVE_SERVICE_URL } from './live-service.js';

export const createPhones = (window) =>
  createPhoneHost({ window, game: GAME_ID, padPage: 'pad/', productionUrl: LIVE_SERVICE_URL });
