import { sendTo } from '../sockets/talk.js';
import { countDown, goalReached } from './arena-match.js';
import { ownerOf, ownsPilot } from './arena-seats.js';
import { endMatch, tell } from './arena-tell.js';

export const FLIGHT_ACTIONS = {
  state({ room, seat }, { id, s }) {
    if (room.phase === 'flying' && ownsPilot(room, seat, id)) {
      room.states.set(id, s);
    }
  },

  event({ room, seat }, { id, kind, n, to }) {
    if (!ownsPilot(room, seat, id)) {
      return;
    }

    const event = { type: 'event', id, kind, n };
    if (to === undefined) {
      tell(room, event, seat);
      return;
    }

    const owner = ownerOf(room, to);
    if (owner) {
      sendTo(owner.socket, event);
    }
  },

  down({ room, seat, now }, message) {
    if (room.phase !== 'flying' || !ownsPilot(room, seat, message.id)) {
      return;
    }

    const counted = countDown(room, message, now);
    if (!counted) {
      return;
    }

    tell(room, { type: 'down', ...counted, tally: room.tally });
    if (goalReached(room)) {
      endMatch(room, now);
    }
  },

  ping({ seat, now }, { t }) {
    sendTo(seat.socket, { type: 'pong', t, now });
  },
};
