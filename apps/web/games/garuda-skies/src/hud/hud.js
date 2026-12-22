import { unit } from '../art/colors.js';
import { INTERFACE_COLORS } from '../art/interface.js';
import { clamp } from '../lib/scalar.js';
import { drawnSpot } from '../sim/jet.js';
import { offsetBetween } from '../lib/wrapped.js';
import { layoutFor } from './cockpit-layout.js';
import { drawCockpit } from './cockpit.js';
import { drawAims, drawRivals } from './rivals.js';
import { drawBanner, drawFeed, drawScore } from './notices.js';
import { drawInstruments } from './instruments.js';
import { Lessons } from './lessons.js';

const FEED_SECONDS = 5;
const BANNER_SECONDS = 1.7;
const RED = unit(INTERFACE_COLORS.red);

export class Hud {
  constructor(flight) {
    Object.assign(this, { flight, feed: [], banner: null, hitAt: -9, hurt: 0, storesAt: -9 });
    this.lessons = new Lessons(flight);
    this.tint = new Float32Array(4);
    this.spotOnScreen = null;
  }

  get time() {
    return this.flight.match.time;
  }

  say(words, tone, note = '') {
    this.banner = { words, tone, note, at: this.time };
  }

  tellFall(seat, killer) {
    const { you } = this.flight;
    this.feed.push({ killer, seat, at: this.time });
    this.feed = this.feed.slice(-4);

    if (seat === you) {
      this.say('Shot down', 'red', killer ? `by ${killer.name}` : '');
    } else if (killer === you) {
      this.say(`${seat.name} is down`, 'gold', '+1');
    }
  }

  markHit() {
    this.hitAt = this.time;
  }

  markHurt(amount) {
    this.hurt = Math.max(this.hurt, amount);
  }

  shakeStores() {
    this.storesAt = this.time;
  }

  update(seconds, controls) {
    this.hurt = Math.max(0, this.hurt - seconds * 1.6);
    this.feed = this.feed.filter(({ at }) => this.time - at < FEED_SECONDS);
    this.lessons.update(seconds, controls);
  }

  edgeTint() {
    const { you } = this.flight;
    const share = you.hull / you.aircraft.fight.hull;
    const beat = share < 0.3 && you.alive ? 0.34 + Math.sin(this.time * 7) * 0.16 : 0;
    this.tint.set([...RED, clamp(Math.max(this.hurt, beat), 0, 1)]);

    return this.tint;
  }

  draw(menu, sight) {
    const { flight } = this;
    const { stage } = flight.app;
    const projectWay = (offset) => stage.project(offset, sight.pose.axes, sight.lens);
    const project = (spot) => projectWay(offsetBetween(sight.pose.eye, spot));
    const { pixels, area } = menu;
    const foot = pixels.height - area.thumbs;
    const floor = sight.inside > 0.5 ? layoutFor(pixels, area).top + 16 : foot;
    const scene = { ...sight, menu, pixels, area, hud: this, project, projectWay, floor };
    this.spotOnScreen = project(drawnSpot(flight.you.jet));

    if (sight.inside > 0.01) {
      drawCockpit(scene, flight);
    }

    drawRivals(scene, flight);
    if (flight.you.alive) {
      drawAims(scene, flight);
      drawInstruments(scene, flight);
    }

    drawScore(scene, flight);
    drawFeed(scene, flight);
    if (this.banner && this.time - this.banner.at < BANNER_SECONDS) {
      drawBanner(scene, this.banner, this.time - this.banner.at);
    } else {
      this.lessons.draw(scene);
    }
  }
}
