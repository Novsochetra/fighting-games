import { WORLDS } from '../data/worlds.js';
import { SCREENS } from '../screens/index.js';
import { drawTurnCard } from '../screens/turn-card.js';
import { createMenu } from '../ui/menu.js';
import { Choices } from './choices.js';
import { FlightKeeper } from './flight-keeper.js';
import { RoomKeeper } from './room-keeper.js';
import { Scenery } from './scenery.js';

const LONGEST_STEP = 0.1;
const WIPE_SECONDS = 0.22;

const valueOf = (value, app) => (typeof value === 'function' ? value(app) : value);

export class App {
  constructor(parts) {
    Object.assign(this, parts, { time: 0, changedAt: 0, trail: [], screen: null });
    this.menu = createMenu({
      pixels: this.stage.pixels,
      cue: (sound) => this.audio.play(sound),
    });
    this.choices = new Choices(this);
    this.flights = new FlightKeeper(this);
    this.scenery = new Scenery(this);
    this.keeper = new RoomKeeper(this);
    this.go('title');
  }

  get room() {
    return this.keeper.room;
  }

  save(patch) {
    Object.assign(this.settings, patch);
    this.store(this.settings);
  }

  change(patch) {
    this.save(patch);
    this.audio.applyLevels();
    if (patch.quality) {
      this.pacer.choose(patch.quality);
    }
  }

  mapId() {
    return this.keeper.mapId() ?? WORLDS[this.settings.map].id;
  }

  isFlying() {
    return this.screen === 'flight';
  }

  go(name) {
    const { focus, enter, backdrop } = SCREENS[name];
    if (this.screen && this.screen !== name) {
      this.trail = [...this.trail.filter((step) => step !== name), this.screen].slice(-4);
    }

    Object.assign(this, { screen: name, changedAt: this.time });
    this.menu.enter(valueOf(focus, this));
    enter?.(this);
    this.scenery.set(backdrop);
    this.onScreen(this.isFlying());
  }

  goBack() {
    this.go(this.trail.pop() ?? 'title');
  }

  worldReady() {
    this.flights.leaveWorld(this.worlds.current.world);
    this.scenery.renew(SCREENS[this.screen].backdrop);
  }

  isUpright() {
    return this.stage.area().isPhone && this.stage.isPortrait();
  }

  frame(milliseconds) {
    const seconds = Math.min(milliseconds / 1000, LONGEST_STEP);
    this.time += seconds;
    this.pacer.frame(milliseconds);

    if (this.isUpright()) {
      this.flights.pause();
      drawTurnCard(this.stage.pixels, this.time);
    } else {
      this.drawScreen(seconds);
    }

    this.stage.pixels.show();
  }

  drawScreen(seconds) {
    const { menu, stage, controls } = this;
    if (!this.isFlying()) {
      controls.menu().forEach((event) => menu.hear(event));
    }

    this.keeper.update();
    stage.pixels.clear();
    menu.begin({ time: this.time, area: stage.area(), device: controls.device });

    const screen = SCREENS[this.screen];
    this.drawBehind(seconds, screen);
    screen.draw(menu, this);
    this.wipe();
    this.audio.tune(this.flights.now ? 'flight' : 'menu');
  }

  drawBehind(seconds, { covers }) {
    if (this.flights.now) {
      this.flights.run(seconds);
    } else {
      this.audio.hush();
      if (!covers) {
        this.scenery.run(seconds);
      }
    }
  }

  wipe() {
    const share = (this.time - this.changedAt) / WIPE_SECONDS;
    if (share < 1 && !this.isFlying()) {
      this.stage.pixels.uncover(share);
    }
  }
}
