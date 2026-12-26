const SETTLE = 1;
const WATCH = 4;
const SLOW = 1 / 48;
const GAIN = 0.93;

// a small step can go unseen, as a screen shows a frame only at its next beat
const STEPS = [
  { name: 'land', from: { drawFar: 0.75 }, to: () => ({ drawFar: 0.7 }) },
  {
    name: 'picture',
    from: { quality: 0.5 },
    to: ({ quality }) => ({ quality: Math.max(0.5, quality - 0.3) }),
  },
  {
    name: 'land',
    from: { drawFar: 0.5 },
    to: ({ drawFar }) => ({ drawFar: Math.max(0.5, drawFar - 0.1) }),
  },
];

const isAbove = (options, floor) =>
  Object.entries(floor).every(([name, least]) => options[name] > least);

const isStill = (options, asked) =>
  Object.entries(asked).every(([name, value]) => options[name] === value);

// Gives up a little of the picture when frames come late, and takes it back when that bought
// nothing: a phone saving its battery shows 30 frames a second however little there is to draw.
export class SteadyPace {
  constructor() {
    this.useless = new Set();
    this.trial = null;
    this.restart();
  }

  restart() {
    this.waited = 0;
    this.seconds = 0;
    this.frames = 0;
  }

  watch(dt, scene, options) {
    if (scene !== this.scene) {
      this.scene = scene;
      this.trial = null;
      this.restart();
    }

    this.waited += dt;
    if (this.waited > SETTLE) {
      this.seconds += dt;
      this.frames++;
    }

    if (this.seconds < WATCH) {
      return null;
    }

    const each = this.seconds / this.frames;
    this.restart();

    return this.takeBack(each, options) ?? this.giveUp(each, options);
  }

  takeBack(each, options) {
    const { trial } = this;
    this.trial = null;
    if (!trial || each < trial.each * GAIN || !isStill(options, trial.asked)) {
      return null;
    }

    this.useless.add(`${this.scene} ${trial.name}`);

    return trial.before;
  }

  giveUp(each, options) {
    const step =
      each > SLOW &&
      STEPS.find(
        ({ name, from }) => isAbove(options, from) && !this.useless.has(`${this.scene} ${name}`),
      );
    if (!step) {
      return null;
    }

    const asked = step.to(options);
    const before = Object.fromEntries(Object.keys(asked).map((name) => [name, options[name]]));
    this.trial = { name: step.name, each, asked, before };

    return asked;
  }
}
