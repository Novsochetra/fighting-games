import { createCameras } from '../cameras/cameras.js';
import { worldOf } from '../data/worlds.js';
import { Hud } from '../hud/hud.js';
import { rollSide } from '../input/controls.js';
import { DEGREE, clamp } from '../lib/scalar.js';
import { lengthOf } from '../lib/vectors.js';
import { offsetBetween } from '../lib/wrapped.js';
import { missilesAt } from '../sim/launching.js';
import { spotOf } from '../sim/jet.js';
import { orderFrom } from '../sim/orders.js';
import { Session } from '../scene/session.js';
import { passingNear, react } from './feedback.js';
import { Watch } from './watch.js';

export class Flight {
  constructor({ app, world, terrain, match, you }) {
    Object.assign(this, { app, match, you });
    this.session = new Session({ world, match, you });
    this.cameras = createCameras(you, {
      terrain,
      isPortrait: () => app.stage.isPortrait(),
      startView: app.settings.view,
    });
    this.hud = new Hud(this);
    this.watch = new Watch(this);
    this.home = this.homeOf(world.id);
    this.reveal = 0;
    this.warnAt = 0;
  }

  homeOf(id) {
    const { start } = worldOf(id);

    return { heading: start.heading * DEGREE, height: start.y };
  }

  play(sound, options) {
    this.app.audio.play(sound, options);
  }

  shake(amount) {
    if (this.app.settings.shake) {
      this.cameras.shake(amount);
    }
  }

  rumble(pattern) {
    this.app.rumble(pattern);
  }

  seatOf = (id) => this.match.seats.find((seat) => seat.id === id) ?? null;

  distanceTo(spot) {
    return lengthOf(offsetBetween(spotOf(this.you.jet), spot));
  }

  watchMissile() {
    if (this.you.lock.target === null) {
      this.cameras.watch();
    }
  }

  press(name, controls) {
    const { you, match } = this;
    if (name === 'view') {
      this.cameras.next();
      this.play('view');
    } else if (name === 'fire') {
      if (you.alive && !match.fire(you)) {
        this.play('empty');
        this.hud.shakeStores();
      }
    } else if (name.startsWith('roll')) {
      match.roll(you, rollSide(name, controls));
    }
  }

  // From above the jet follows the cursor on the screen, not the stick's lean.
  aimFor(controls) {
    if (controls.device !== 'mouse' || !this.hud.spotOnScreen) {
      return { x: controls.x, y: controls.y };
    }

    const { innerWidth, innerHeight } = this.app.window;
    const reach = Math.min(innerWidth, innerHeight) * 0.46;
    const [x, y] = this.hud.spotOnScreen;
    const { width, height } = this.app.stage.pixels;

    return {
      x: controls.x - ((x / width - 0.5) * innerWidth) / reach,
      y: controls.y - ((0.44 - y / height) * innerHeight) / reach,
    };
  }

  orders(controls) {
    return orderFrom(controls, {
      match: this.match,
      you: this.you,
      view: this.cameras.name(),
      aim: this.aimFor(controls),
      settings: this.app.settings,
      home: this.home,
    });
  }

  update(seconds, controls) {
    controls.actions.forEach((name) => this.press(name, controls));
    this.app.keeper.net?.update(seconds);
    this.session.update(seconds, this.orders(controls)).forEach((event) => react(this, event));
    this.cameras.update(seconds, controls.look);
    this.hud.update(seconds, controls);
    this.warn();
    this.reveal = Math.min(2, this.reveal + seconds * 1.8);
    this.watch.update(seconds);
  }

  warn() {
    const { match, you } = this;
    const nearest = Math.min(...missilesAt(match, you).map(({ gap }) => gap ?? Infinity), 1e6);
    if (nearest < 2400 && match.time > this.warnAt) {
      this.play('warning');
      this.warnAt = match.time + clamp(nearest / 3200, 0.14, 0.6);
    }
  }

  draw(menu, isFlying) {
    const { app, you, match } = this;
    const pose = this.watch.pose();
    const inside = this.watch.presence();
    const lens = app.stage.lensFor(pose);
    const view = this.session.viewFor({
      pose,
      lens,
      inside,
      edge: this.hud.edgeTint(),
      reflect: app.pacer.reflects,
      reveal: this.reveal,
    });

    app.stage.renderer.draw(view);
    if (isFlying) {
      this.hud.draw(menu, { pose, lens, inside });
    }

    app.audio.follow(you.jet, { inside, beside: passingNear(you, match.seats) });
  }
}
