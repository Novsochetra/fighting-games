const SAMPLE_MS = 800;
const SLOW_MS = 21.5;
const HELD_TO_THIRTY_MS = 40;
const WORTH = 0.94;
const LONGEST_MS = 1500;

function createMeter() {
  let frames = 0;
  let total = 0;

  return (milliseconds) => {
    frames += 1;
    total += milliseconds;
    if (total < SAMPLE_MS) {
      return 0;
    }

    const average = total / frames;
    frames = 0;
    total = 0;

    return average;
  };
}

// A screen held to 30 frames a second is slow at any size, so a drop that wins nothing is taken
// back.
export class Pacer {
  constructor(stage) {
    Object.assign(this, { stage, measure: createMeter(), slow: 0, before: 0 });
    this.reflects = true;
    this.isSettled = false;
  }

  choose(quality) {
    this.reflects = quality !== 'fast';
    this.isSettled = quality !== 'auto';
    this.slow = 0;
    this.stage.setExtra(quality === 'fast' ? 1 : 0);
  }

  frame(milliseconds) {
    const average = this.isSettled || milliseconds > LONGEST_MS ? 0 : this.measure(milliseconds);
    if (!average) {
      return;
    }

    if (this.before) {
      this.judge(average);
    }

    this.slow = average > SLOW_MS ? this.slow + 1 : 0;
    if (this.slow >= 2 && !this.isSettled) {
      this.cheapen(average);
    }
  }

  judge(average) {
    const wonNothing = average >= this.before * WORTH && average < HELD_TO_THIRTY_MS;
    this.before = 0;

    if (wonNothing && this.stage.extra > 0) {
      this.stage.setExtra(this.stage.extra - 1);
      this.isSettled = true;
    }
  }

  cheapen(average) {
    this.before = average;
    this.slow = 0;

    if (this.reflects) {
      this.reflects = false;
    } else if (this.stage.canCoarsen()) {
      this.stage.setExtra(this.stage.extra + 1);
    } else {
      this.isSettled = true;
    }
  }
}
