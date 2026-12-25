import { makeSite } from '../../src/land/cave/site.js';

export const TOP = 1000;

// the flat map has its east along z and its north along x when the hub stands on the pole
export const siteOn = (groundAt) =>
  makeSite({
    at: [0, 1, 0],
    top: TOP,
    radius: TOP,
    land: ([north, up, east]) => TOP + groundAt((east / up) * TOP, (north / up) * TOP),
  });

export const straightRoad = {
  spotAt: (metres) => ({ x: metres, y: 0, across: { x: 0, y: 1 } }),
};
