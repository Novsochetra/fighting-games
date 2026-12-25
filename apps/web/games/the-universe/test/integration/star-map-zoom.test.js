import { describe, expect, it, vi } from 'vitest';
import { homeStar } from '../../src/sim/galaxy.js';
import { DEFAULTS } from '../../src/sim/universe.js';
import { Vector3 } from '../../src/vendor/three/three.module.min.js';
import { Chart } from '../../src/view/chart.js';
import { Game } from '../../src/view/game.js';

const HOME = homeStar(DEFAULTS);
const NEARER = 0.5;

function openChart() {
  const chart = new Chart();
  chart.open(DEFAULTS, HOME);

  return chart;
}

function zoomIn(chart) {
  for (let i = 0; i < 6; i++) {
    chart.zoom(NEARER);
  }
}

describe('zooming in on the star map', () => {
  it('comes close to the star you are at, the way back to the ship', () => {
    const chart = openChart();
    expect(chart.isCloseToHere).toBe(false);

    zoomIn(chart);
    expect(chart.isCloseToHere).toBe(true);
  });

  it('is no way back at another star', () => {
    const chart = openChart();
    chart.goal.x += 9;

    zoomIn(chart);
    expect(chart.isCloseToHere).toBe(false);
  });
});

describe('the ship after a look at the star map', () => {
  const sailAt = (x) =>
    Object.fromEntries(['rel', 'fwd', 'up', 'quat', 'look'].map((name) => [name, new Vector3(x)]));

  const parkedGame = (board) =>
    Object.assign(Object.create(Game.prototype), { focus: 2, sail: sailAt(7), board });

  it('waits where it was', () => {
    const game = parkedGame(vi.fn(() => true));
    game.leftShip = game.shipPlace();
    game.sail = sailAt(0);

    game.boardAgain();
    expect(game.board).toHaveBeenCalledWith(2);
    expect(game.sail.rel.x).toBe(7);
    expect(game.sail.look.x).toBe(7);
  });

  it('goes to another planet if its own is gone', () => {
    const game = parkedGame(() => {
      game.focus = 0;

      return true;
    });
    game.leftShip = game.shipPlace();
    game.sail = sailAt(0);

    game.boardAgain();
    expect(game.sail.rel.x).toBe(0);
  });
});
