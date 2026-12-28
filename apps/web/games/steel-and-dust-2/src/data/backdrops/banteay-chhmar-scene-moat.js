const LEAD = 534;
const BEHIND_THE_WALL = [1108, 1148];
// the middle of the screen as the next sky comes in: late, as the wall already hides most of this one
const SKY_TURNS = [1200, 1302];
// the near plane's picture goes on where the causeway's stops: its first column in the lake's own count,
// and how far the lake has gone by as the zone begins
const NEAR_FROM = 1290;
const LAKE_BEFORE = 1986;

const moat = (name, parallax) => ({
  name,
  parallax,
  anchor: 'zone',
  shiftX: -LEAD * parallax,
  once: true,
  fadeOut: BEHIND_THE_WALL,
});

// the lake's far planes, with the wall that grows, are the causeway's: they run on through this zone
export const MOAT_SCENE = {
  plate: { name: 'moat-plate', parallax: 0.03, shiftX: -16, turnAt: SKY_TURNS },
  layers: [
    {
      ...moat('moat-near', 0.62),
      shiftX: NEAR_FROM - LAKE_BEFORE * 0.62,
      ripple: { top: 152, amount: 1, period: 150 },
    },
    moat('moat-lotus', 0.85),
  ],
  fronts: [{ ...moat('moat-front', 1.3), fade: true }],
  ambient: [],
};
