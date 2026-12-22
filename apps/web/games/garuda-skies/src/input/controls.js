import { approach, clamp } from '../lib/scalar.js';
import { createGlance } from './glance.js';
import { FLIGHT_KEYS, HELD_KEYS, MENU_KEYS } from './keys.js';
import { createMouseStick } from './pointer.js';

const STILL = { x: 0, y: 0, burner: false };
const ROLLS = { rollLeft: -1, rollRight: 1 };
const KEY_CLIMB = 0.8;

export const rollSide = (action, stick) => ROLLS[action] ?? (stick.x < 0 ? -1 : 1);

export class Controls {
  constructor(pad, { device = 'mouse' } = {}) {
    this.pad = pad;
    this.mouse = createMouseStick();
    this.glance = createGlance();
    this.held = new Set();
    this.keys = { x: 0, y: 0 };
    this.thumb = { x: 0, y: 0, burner: false };
    this.padStick = STILL;
    this.device = device;
    this.actions = [];
    this.events = [];
    this.isSteered = false;
  }

  act(name, device) {
    this.device = device;
    this.actions.push(name);
  }

  steer(device) {
    this.device = device;
    this.isSteered = true;
  }

  lean(x, y) {
    Object.assign(this.thumb, { x: clamp(x, -1, 1), y: clamp(-y, -1, 1) });
    this.steer('touch');
  }

  burn(isOn) {
    this.thumb.burner = isOn;
    this.device = 'touch';
  }

  keyDown({ code, repeat }, isFlying) {
    const hold = HELD_KEYS[code];
    if (hold) {
      this.held.add(hold);
    }

    if (!isFlying) {
      this.events.push({ type: 'key', ...MENU_KEYS[code], code });
    } else if (hold && hold !== 'burner') {
      this.steer('keys');
    } else if (FLIGHT_KEYS[code] && !repeat) {
      this.actions.push(FLIGHT_KEYS[code]);
    }
  }

  keyUp({ code }) {
    this.held.delete(HELD_KEYS[code]);
  }

  letGo() {
    this.held.clear();
    this.mouse.rest();
    this.glance.rest();
    Object.assign(this.thumb, { x: 0, y: 0, burner: false });
  }

  reset() {
    this.isSteered = false;
    this.actions = [];
    this.glance.rest();
  }

  readPad() {
    const stick = this.pad.flight();
    this.padStick = stick ?? STILL;
    if (!stick) {
      return;
    }

    stick.presses.forEach((name) => this.act(name, 'pad'));
    if (stick.x || stick.y || stick.burner) {
      this.steer('pad');
    }
  }

  readKeys(seconds) {
    const isHeld = (name) => Number(this.held.has(name));
    const x = isHeld('right') - isHeld('left');
    const y = isHeld('up') - isHeld('down');
    this.keys.x = approach(this.keys.x, x, x ? 5 : 9, seconds);
    this.keys.y = approach(this.keys.y, y * KEY_CLIMB, y ? 4 : 9, seconds);
  }

  flight(seconds) {
    this.mouse.update(seconds);
    this.glance.update(seconds);
    this.readPad();
    this.readKeys(seconds);

    const sticks = {
      mouse: this.mouse.stick,
      keys: this.keys,
      touch: this.thumb,
      pad: this.padStick,
    };
    const { x, y } = sticks[this.device];
    const burns = [this.mouse.isBurning(), this.held.has('burner'), this.thumb.burner];

    return {
      x,
      y,
      device: this.device,
      isSteered: this.isSteered,
      look: this.glance.look,
      burner: burns.some(Boolean) || this.padStick.burner,
      actions: this.actions.splice(0),
    };
  }

  menu() {
    const presses = this.pad.menu();
    if (presses.length) {
      this.device = 'pad';
    }

    return [...this.events.splice(0), ...presses];
  }
}
