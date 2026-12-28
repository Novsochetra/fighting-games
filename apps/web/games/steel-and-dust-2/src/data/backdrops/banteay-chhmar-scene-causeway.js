// the lake begins on the screen's right edge as the camera is this far before the zone
const LEAD = 534;
// offsets of the camera into the zone: the far temple comes out of the haze once the dry lake's own view of
// it is behind the fig, and is lost in it as the boat leaves the quay; the gallery's wall fills the screen
// where the lake ends
const OUT_OF_THE_HAZE = [-330, -180];
const INTO_THE_HAZE = [1250, 1560];
const BEHIND_THE_WALL = [2560, 2600];
// what is mirrored in still water trembles from the row under its shore down
const trembles = (top) => ({ ripple: { top, amount: 1, period: 150 } });

// the causeway and the moat lie in one lake: its far planes run on through both, so nothing in them
// changes where the zones meet. Column 0 is at the screen's left as the lake begins
const lake = (name, parallax) => ({
  name,
  parallax,
  anchor: 'zone',
  shiftX: -LEAD * parallax,
  once: true,
  fadeOut: BEHIND_THE_WALL,
});

export const CAUSEWAY_SCENE = {
  plate: { name: 'causeway-plate', parallax: 0.03, shiftX: -16 },
  layers: [
    // the road of light lies under the sun, which keeps its place on the screen
    { ...lake('moat-glitter', 0), shiftX: 58, ripple: { top: 98, amount: 1, period: 110 } },
    { ...lake('lake-far', 0.07), ...trembles(101) },
    {
      ...lake('lake-temple', 0.07),
      ...trembles(101),
      fadeIn: OUT_OF_THE_HAZE,
      fadeOut: INTO_THE_HAZE,
    },
    { ...lake('lake-wall', 0.18), ...trembles(108) },
    { ...lake('lake-front-wall', 0.36), ...trembles(125) },
    { ...lake('causeway-islets', 0.42), ...trembles(124) },
    { ...lake('causeway-near', 0.62), ...trembles(150) },
  ],
  fronts: [{ ...lake('causeway-bank', 1.25), fade: true }],
  ambient: [],
};
