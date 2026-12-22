import { arenaAddress } from './live-service.js';
import { createServerClock } from './server-clock.js';

const PING_MS = 2500;

const CLOSED_WORDS = {
  4400: 'That callsign cannot fly',
  4404: 'No room has that code',
  4409: 'That room is full',
  4429: 'Too many tries. Wait a minute',
  4503: 'The server is full. Try later',
  4000: 'The room was closed',
};

const readMessage = (data) => {
  try {
    return JSON.parse(data);
  } catch {
    return {};
  }
};

export class Room {
  constructor({ window, ask, hears }) {
    Object.assign(this, { window, hears, status: 'joining', code: null, you: 0, now: null });
    this.clock = createServerClock(() => Date.now());
    this.socket = new window.WebSocket(arenaAddress(window.location, ask));
    this.timer = window.setInterval(() => this.ping(), PING_MS);

    this.socket.addEventListener('open', () => this.ping());
    this.socket.addEventListener('message', ({ data }) => this.hear(readMessage(data)));
    this.socket.addEventListener('close', ({ code }) => this.closed(code));
  }

  say(message) {
    if (this.socket.readyState === this.window.WebSocket.OPEN) {
      this.socket.send(JSON.stringify(message));
    }
  }

  ping() {
    this.say({ type: 'ping', t: Date.now() });
  }

  isMaker() {
    return this.now?.maker === this.you;
  }

  hear(message) {
    if (this.status === 'closed') {
      return;
    }

    if (message.type === 'welcome') {
      this.clock.setRough(message.now);
      Object.assign(this, { status: 'open', code: message.code, you: message.you });
    }

    if (message.room) {
      this.now = message.room;
      this.hears.room(this);
    } else if (message.type === 'pong') {
      this.clock.hear(message);
    } else {
      this.hears.news(message);
    }
  }

  closed(code) {
    if (this.status === 'closed') {
      return;
    }

    const words = this.status === 'open' ? 'The connection was lost' : 'The server does not answer';
    this.status = 'closed';
    this.error = CLOSED_WORDS[code] ?? words;
    this.window.clearInterval(this.timer);
    this.hears.closed(this);
  }

  leave() {
    this.status = 'closed';
    this.window.clearInterval(this.timer);
    this.socket.close();
  }
}
