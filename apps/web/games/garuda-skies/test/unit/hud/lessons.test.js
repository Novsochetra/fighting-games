import { describe, expect, it, vi } from 'vitest';
import { Lessons } from '../../../src/hud/lessons.js';

const LONG = 60;
const LESSONS_BEFORE_LOOKING = 5;

function atTheLastLesson(device) {
  const app = { settings: { taught: false }, save: vi.fn() };
  const you = { jet: {}, rails: [] };
  const lessons = new Lessons({
    app,
    you,
    cameras: { name: () => 'chase' },
    match: { phase: 'flying' },
  });
  const controls = { device, look: { x: 0, y: 0 }, actions: [] };
  for (let i = 0; i < LESSONS_BEFORE_LOOKING; i++) {
    lessons.update(LONG, controls);
  }

  return { lessons, controls, app };
}

describe('the lesson of looking round', () => {
  it('is for a finger, and ends once the sky was dragged', () => {
    const { lessons, controls, app } = atTheLastLesson('touch');
    lessons.update(1, controls);
    expect(lessons.isOver).toBe(false);

    controls.look.x = 0.4;
    lessons.update(1, controls);
    lessons.update(1, controls);
    expect(lessons.isOver).toBe(true);
    expect(app.save).toHaveBeenCalledWith({ taught: true });
  });

  it('is passed over for keys, which cannot look round', () => {
    const { lessons, controls } = atTheLastLesson('keys');
    lessons.update(0, controls);

    expect(lessons.isOver).toBe(true);
  });
});
