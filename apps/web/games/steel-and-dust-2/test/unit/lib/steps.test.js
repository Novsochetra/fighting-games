import { describe, expect, it } from 'vitest';
import { finishSteps } from '../../../src/lib/steps.js';

describe('work written as steps', () => {
  it('is all done at once when asked, in order, and gives back what it comes to', () => {
    const done = [];
    function* work() {
      done.push('first');
      yield;

      done.push('second');

      return 'result';
    }

    expect(finishSteps(work())).toBe('result');
    expect(done).toEqual(['first', 'second']);
  });
});
