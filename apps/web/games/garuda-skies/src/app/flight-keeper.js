import { startOffline } from './offline-match.js';

const RESULTS_AFTER = 3;
const HANDS_OFF = { isSteered: false, burner: false, actions: [] };

export class FlightKeeper {
  constructor(app) {
    Object.assign(this, { app, now: null });
  }

  takeOff() {
    this.fly(startOffline(this.app));
  }

  fly(flight) {
    this.now = flight;
    this.app.scenery.clear();
    this.app.controls.reset();
    this.app.go('flight');
  }

  pause() {
    const { app } = this;
    if (app.isFlying()) {
      app.controls.letGo();
      app.audio.play('back');
      app.go('pause');
    }
  }

  resume() {
    this.app.controls.reset();
    this.app.go(this.now ? 'flight' : 'mode');
  }

  again() {
    const { room } = this.app;
    if (room) {
      room.say({ type: 'again' });
    } else {
      this.takeOff();
    }
  }

  quit() {
    this.now = null;
    if (this.app.room) {
      this.app.keeper.quit();
    } else {
      this.app.go('mode');
    }
  }

  leaveWorld(world) {
    if (this.now && this.now.session.world !== world) {
      this.now = null;
    }
  }

  // Offline, a menu over the flight stops the clock. A room's match waits for nobody.
  isStill() {
    const { app } = this;

    return !app.isFlying() && app.screen !== 'results' && !app.room;
  }

  run(seconds) {
    const { app, now } = this;
    if (!this.isStill()) {
      const controls = app.controls.flight(seconds);
      const isHeld = app.isFlying() && now.match.phase !== 'over';
      now.update(seconds, isHeld ? controls : { ...controls, ...HANDS_OFF });
      this.watchTheEnd();
      if (controls.actions.includes('pause')) {
        this.pause();
      }
    }

    now.draw(app.menu, app.isFlying());
  }

  watchTheEnd() {
    if (this.now.watch.overFor > RESULTS_AFTER && this.app.isFlying()) {
      this.app.controls.letGo();
      this.app.go('results');
    }
  }
}
