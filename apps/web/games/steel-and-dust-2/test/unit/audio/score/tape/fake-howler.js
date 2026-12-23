import { vi } from 'vitest';

// a Howl that is loaded at once, whose fades land at once and end when `endFades` says so
export function fakeHowler() {
  let sounds = 0;

  class FakeHowl {
    constructor(options) {
      Object.assign(this, { options, heard: options.volume ?? 1, isLoaded: true, waiting: [] });
      this._sounds = [{ _node: { disconnect: vi.fn() } }];
      this.play = vi.fn(() => ++sounds);
      this.stop = vi.fn();
      this.unload = vi.fn();
      this.once = vi.fn((_, whenFaded) => this.waiting.push(whenFaded));
      this.fade = vi.fn((from, to) => {
        this.heard = to;
      });
      this.volume = vi.fn(() => this.heard);
    }

    state() {
      return this.isLoaded ? 'loaded' : 'loading';
    }
  }

  return { Howl: FakeHowl, Howler: {} };
}

export const endFades = ({ layers }) =>
  layers.forEach(({ howl }) => howl.waiting.splice(0).forEach((whenFaded) => whenFaded()));
