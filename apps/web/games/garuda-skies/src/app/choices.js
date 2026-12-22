import { AIRCRAFT } from '../data/aircraft.js';
import { makeCallsign } from '../data/callsigns.js';
import { askWhoIsFlying } from '../online/live-service.js';

export const CODE_LENGTH = 6;

export class Choices {
  constructor(app) {
    Object.assign(this, { app, mode: 'dogfight', lastLook: app.settings.look, tab: 0, typed: '' });
    Object.assign(this, { pilots: null, isServerSilent: false });
  }

  setMode(mode) {
    this.mode = mode;
    this.app.go(mode === 'online' ? 'online' : 'map');
  }

  setMap(map = this.app.settings.map) {
    const { app } = this;
    app.save({ map });
    app.worlds.want(app.mapId());
    app.go('hangar');
  }

  pickJet(look) {
    const { app } = this;
    if (look === app.settings.look) {
      return;
    }

    this.lastLook = app.settings.look;
    app.save({ look });
    app.room?.say({ type: 'look', look });
    app.scenery.renew('hangar');
  }

  stepJet(by) {
    const { app } = this;
    app.audio.play('move');
    this.pickJet((app.settings.look + by + AIRCRAFT.length) % AIRCRAFT.length);
    app.menu.focus = 'go';
  }

  pickByKey(key) {
    const look = Number(key.replace('Digit', '')) - 1;
    if (!AIRCRAFT[look]) {
      return false;
    }

    this.stepJet(look - this.app.settings.look);

    return true;
  }

  typeLetter(letter) {
    this.typed = (this.typed + letter).slice(0, CODE_LENGTH);
    if (this.typed.length === CODE_LENGTH) {
      this.app.keeper.join({ role: 'join', code: this.typed });
    }
  }

  eraseLetter() {
    this.typed = this.typed.slice(0, -1);
  }

  newCallsign() {
    this.app.save({ name: makeCallsign() });
  }

  async askWhoIsFlying() {
    const { window } = this.app;
    this.pilots = await askWhoIsFlying({
      fetch: (...ask) => window.fetch(...ask),
      location: window.location,
    });
    this.isServerSilent = this.pilots === null;
  }
}
