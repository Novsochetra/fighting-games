import { describe, expect, it } from 'vitest';
import { makeCells } from '../../../../src/land/ridge/cells.js';
import { makeNetwork } from '../../../../src/land/ridge/network.js';
import { MOST_LINKS } from '../../../../src/land/ridge/shape.js';
import { apart } from '../../../../src/land/vectors.js';

const RADIUS = 1594;

function piecesOf({ hubs, links }) {
  const roots = hubs.map((_, id) => id);
  const rootOf = (id) => (roots[id] === id ? id : rootOf(roots[id]));
  links.forEach(({ from, to }) => {
    roots[rootOf(from)] = rootOf(to);
  });
  const sizes = {};
  hubs.forEach((_, id) => {
    sizes[rootOf(id)] = (sizes[rootOf(id)] ?? 0) + 1;
  });

  return Object.values(sizes).sort((one, other) => other - one);
}

describe('the network of ridges', () => {
  it('is the same for the same seed, and another one for another seed', () => {
    expect(makeNetwork(7, RADIUS)).toEqual(makeNetwork(7, RADIUS));
    expect(makeNetwork(8, RADIUS).hubs[0]).not.toEqual(makeNetwork(7, RADIUS).hubs[0]);
  });

  it('joins most of its hubs into one long road', () => {
    for (const seed of [1, 7, 42, 99]) {
      const network = makeNetwork(seed, RADIUS);
      expect(piecesOf(network)[0]).toBeGreaterThan(network.hubs.length * 0.5);
    }
  });

  it('keeps the true length of each link', () => {
    const { hubs, links } = makeNetwork(42, RADIUS);
    links.forEach(({ from, to, length }) => {
      expect(length).toBeCloseTo(apart(hubs[from].at, hubs[to].at), 9);
    });
  });
});

describe('the cells that find a ridge fast', () => {
  it('never hold more links than the shader reads', () => {
    for (const [seed, radius] of [
      [42, 300],
      [74, RADIUS],
      [37, 2000],
    ]) {
      expect(makeCells(makeNetwork(seed, radius)).fullest).toBeLessThanOrEqual(MOST_LINKS);
    }
  });
});
