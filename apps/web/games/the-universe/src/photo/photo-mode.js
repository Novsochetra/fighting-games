import { clamp } from '../sim/core.js';
import { createPhotoBar } from './photo-bar.js';
import { createShutter } from './shutter.js';
import { createStepBack } from './step-back.js';

const FURTHEST = 0.25;
const LONGEST = 8;

export class PhotoMode {
  isOpen = false;
  lens = 1;
  stepBack = null;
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
    this.lens = this.game.lens = 1;

    if (isOpen) {
      this.stepBack = createStepBack(this.game);
      this.onOpen();
      this.game.lean = this.game.leanWanted = { x: 0, y: 0 };
      this.fit();
    }
  }

  get shortest() {
    return this.stepBack ? FURTHEST : 1;
  }

  change({ lens = this.lens, ...changes }) {
    Object.assign(this.settings, changes);
    this.lens = clamp(lens, this.shortest, LONGEST);
    this.aimLens();
    this.fit();
  }

  // a view wider than the game's own stretches a planet into an egg, so zooming out moves the camera
  aimLens() {
    this.game.lens = Math.max(1, this.lens);
    this.stepBack?.(1 / Math.min(1, this.lens));
  }

  zoom(times) {
    this.change({ lens: this.lens * times });
  }

  fit() {
    if (this.isOpen) {
      const { settings, lens, shortest, game } = this;
      this.bar.show({ ...settings, lens, shortest }, game.size);
    }
  }

  async shoot() {
    const photo = await this.press(this.settings);

    if (photo && this.isOpen) {
      this.sheet.show(photo);
    }
  }

  aim() {
    const { look, lens } = this.game;
    look.x /= lens;
    look.y /= lens;
  }
}
