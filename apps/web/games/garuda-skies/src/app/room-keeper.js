import { WORLDS } from '../data/worlds.js';
import { NetMatch } from '../online/net-match.js';
import { Room } from '../online/room.js';
import { createMatch } from '../sim/match.js';
import { Flight } from './flight.js';

export class RoomKeeper {
  constructor(app) {
    Object.assign(this, { app, room: null, net: null, flownAt: null, error: null });
  }

  mapId() {
    const settings = this.room?.now?.settings;

    return settings && WORLDS[settings.map % WORLDS.length].id;
  }

  join(ask) {
    const { app } = this;
    this.error = null;
    const { name, look } = app.settings;
    this.flownAt = null;
    this.room = new Room({
      window: app.window,
      ask: { ...ask, name, look },
      hears: {
        room: () => this.net?.renew(),
        news: (message) => this.net?.hear(message),
        closed: (room) => this.quit(room.error),
      },
    });
    app.go('joining');
  }

  quit(error = null) {
    this.room?.leave();
    Object.assign(this, { room: null, net: null, flownAt: null, error });
    this.app.flights.now = null;
    this.app.go('online');
  }

  update() {
    if (!this.room?.now) {
      return;
    }

    const { app, room } = this;
    const { phase, startsAt } = room.now;
    app.worlds.want(this.mapId());

    if (phase === 'lobby' && app.screen !== 'lobby') {
      this.openLobby();
    } else if (phase === 'flying' && this.flownAt !== startsAt) {
      this.takeOff();
    } else if (phase === 'over' && !app.flights.now && app.screen !== 'joining') {
      app.go('joining');
    }
  }

  openLobby() {
    const { app } = this;
    this.net = null;
    app.flights.now = null;
    app.go('lobby');
  }

  takeOff() {
    const { app, room } = this;
    if (!app.worlds.isReady(this.mapId())) {
      if (app.screen !== 'joining') {
        app.flights.now = null;
        app.go('joining');
      }

      return;
    }

    const { world, terrain } = app.worlds.current;
    const net = new NetMatch({ room, world: world.id, terrain });
    const seats = net.makeSeats();

    const { settings, startsAt } = room.now;
    const rules = { ...settings, countdown: 4 };
    const match = createMatch({ terrain, seats, rules, link: net.link });
    net.join(match);
    Object.assign(this, { net, flownAt: startsAt });

    const you = seats.find(({ id }) => id === room.you);
    app.flights.fly(new Flight({ app, world, terrain, match, you }));
  }
}
