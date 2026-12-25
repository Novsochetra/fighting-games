// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { UI } from '../../src/ui.js';

const END = 2400;
const star = { id: 'galon', name: 'Galon', kind: 'hyper', mass: 30, planets: 0 };

let screen;
const nameInList = () => document.querySelector('#worlds .on small').textContent;

beforeEach(() => {
  document.body.innerHTML = '<nav id="worlds"></nav>';
  screen = Object.assign(Object.create(UI.prototype), {
    g: { planets: [], focus: -1, mode: 'orbit' },
    s: { star },
    star,
    end: END,
  });
});

describe('the star in the list of places', () => {
  it('is named by what is left of it as soon as it dies, and by its kind again before that', () => {
    screen.watchStar(END - 100);
    expect(nameInList()).toBe('Blue hypergiant');

    screen.watchStar(END + 100);
    expect(nameInList()).toBe('Black hole');

    screen.watchStar(END - 100);
    expect(nameInList()).toBe('Blue hypergiant');
  });
});
