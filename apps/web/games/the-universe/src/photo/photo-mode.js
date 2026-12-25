import { clamp } from '../sim/core.js';
import { createPhotoBar } from './photo-bar.js';
import { createShutter } from './shutter.js';
import { turnShipView } from './turn-ship-view.js';

const WIDEST = 0.5;
const LONGEST = 8;
const IN_SHIP = ['ship', 'deep'];

export class PhotoMode {
  isOpen = false;
  settings = { shape: 'screen', size: '4k', hasCaption: true };

  constructor({ game, find, body, darkroom, sheet, words, isPhone, onOpen }) {
    Object.assign(this, { game, body, sheet, onOpen });

    this.bar = createPhotoBar({ find, isPhone, change: (changes) => this.change(changes) });
    this.press = createShutter({ game, bar: this.bar, words, darkroom, isPhone });
    find('photoShoot').addEventListener('click', () => this.shoot());
    find('photoClose').addEventListener('click', () => this.toggle(false));
  }

  get isShowing() {
    return this.sheet.isOpen;
  }

  toggle(isOpen = !this.isOpen) {
    this.isOpen = isOpen;
    this.body.classList.toggle('photo', isOpen);
    this.game.lens = 1;

    if (isOpen) {
      this.onOpen();
      this.game.lean = this.game.leanWanted = { x: 0, y: 0 };
      this.fit();
    }
  }

  change({ lens = this.game.lens, ...changes }) {
    Object.assign(this.settings, changes);
    this.game.lens = clamp(lens, WIDEST, LONGEST);
    this.fit();
  }

  zoom(times) {
    this.change({ lens: this.game.lens * times });
  }

  fit() {
    if (this.isOpen) {
      this.bar.show({ ...this.settings, lens: this.game.lens }, this.game.size);
    }
  }

  async shoot() {
    const photo = await this.press(this.settings);

    if (photo && this.isOpen) {
      this.sheet.show(photo);
    }
  }

  aim() {
    const { look, lens, mode, sail } = this.game;
    look.x /= Math.max(1, lens);
    look.y /= Math.max(1, lens);

    if (IN_SHIP.includes(mode)) {
      turnShipView(sail, look);
      look.x = look.y = 0;
    }
  }
}
