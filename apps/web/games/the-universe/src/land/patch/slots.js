export class Slots {
  constructor(count) {
    this.count = count;
    this.now = 0;
    this.forget();
  }

  forget() {
    this.held = new Map();
    this.usedAt = new Float64Array(this.count).fill(-1);
  }

  nextFrame() {
    this.now++;
  }

  take(key) {
    const known = this.held.get(key);
    const slot = known ?? this.free();
    if (slot === null) {
      return null;
    }

    this.held.delete(key);
    this.held.set(key, slot);
    this.usedAt[slot] = this.now;

    return { slot, isNew: known === undefined };
  }

  free() {
    if (this.held.size < this.count) {
      return this.held.size;
    }

    const [oldest, slot] = this.held.entries().next().value;
    // a slot used in this frame is still to be drawn
    if (this.usedAt[slot] === this.now) {
      return null;
    }

    this.held.delete(oldest);

    return slot;
  }
}
