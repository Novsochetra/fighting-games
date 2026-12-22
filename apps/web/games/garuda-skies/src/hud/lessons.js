import { drawCard } from '../ui/cards.js';
import { widthOf, write } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';

const DONE_SECONDS = 0.7;
const LONGEST_SECONDS = 9;

const LESSONS = [
  {
    done: (controls) => controls.isSteered && Math.hypot(controls.x, controls.y) > 0.3,
    words: {
      mouse: 'Move the mouse to steer',
      keys: 'Arrow keys steer',
      pad: 'Left stick steers',
      touch: 'Drag the left stick to steer',
    },
  },
  {
    done: (controls) => controls.burner,
    words: {
      mouse: 'Hold the left button: afterburner',
      keys: 'Hold Shift: afterburner',
      pad: 'Hold RT: afterburner',
      touch: 'Hold BOOST: afterburner',
    },
  },
  {
    done: (_controls, { you }) => you.jet.rollLeft > 0,
    words: {
      mouse: 'Click the left button: barrel roll',
      keys: 'Q or E: barrel roll',
      pad: 'A: barrel roll',
      touch: 'Tap ROLL: barrel roll, it shakes off missiles',
    },
  },
  {
    done: (_controls, { you }) => you.rails.some((wait) => wait > 0),
    words: {
      mouse: 'Right button: missile. Your gun fires alone',
      keys: 'F: missile. Your gun fires alone',
      pad: 'X: missile. Your gun fires alone',
      touch: 'Tap FIRE: missile. Your gun fires alone',
    },
  },
  {
    done: (_controls, { cameras }) => cameras.name() !== 'chase',
    words: {
      mouse: 'Space: change the view',
      keys: 'Space: change the view',
      pad: 'Y: change the view',
      touch: 'Tap VIEW: change the view',
    },
  },
  {
    done: ({ look }) => Math.hypot(look.x, look.y) > 0.12,
    words: { touch: 'Drag the sky to look round' },
  },
];

const wordsOf = ({ words }, device) => words[device] ?? words.mouse;

export class Lessons {
  constructor(flight) {
    Object.assign(this, { flight, step: 0, shown: 0, doneFor: 0, device: 'mouse' });
    this.isOver = flight.app.settings.taught;
  }

  update(seconds, controls) {
    const lesson = LESSONS[this.step];
    if (this.isOver || !lesson || this.flight.match.phase === 'over') {
      return;
    }

    this.device = controls.device;
    if (!wordsOf(lesson, this.device)) {
      this.next();
      return;
    }

    this.shown += seconds;
    if (this.doneFor > 0 || lesson.done(controls, this.flight)) {
      this.doneFor += seconds;
    }

    if (this.doneFor > DONE_SECONDS || this.shown > LONGEST_SECONDS) {
      this.next();
    }
  }

  next() {
    Object.assign(this, { step: this.step + 1, shown: 0, doneFor: 0 });
    if (this.step === LESSONS.length) {
      this.isOver = true;
      this.flight.app.save({ taught: true });
    }
  }

  draw({ pixels, area }) {
    const lesson = LESSONS[this.step];
    const words = lesson && wordsOf(lesson, this.device);
    if (this.isOver || !words) {
      return;
    }

    const isDone = this.doneFor > 0;
    const width = widthOf(words) + 30;
    const y = area.top + (area.isUpright ? 74 : 52);
    const box = { x: area.middle - Math.round(width / 2), y, width, height: 17 };
    drawCard(pixels, { ...box, line: isDone ? PAINT.teal : PAINT.gold, grid: false });
    pixels.box([box.x + 8, box.y + 6, 5, 5], isDone ? PAINT.teal : PAINT.gold);
    const color = isDone ? PAINT.teal : PAINT.bone;
    write(pixels, words, { x: box.x + 20, y: box.y + 5, color });
  }
}
