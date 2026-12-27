// it stands (0), drinks (1), looks back (5) and drinks the other way (6), and flies off up and ahead as a hero comes near:
// wings up (2), level (3), down (4). Those of one flock each have their own time to drink and to go, and their own climb
const egret = (near, { rests = [0, 0, 1, 0], ...own } = {}) => ({
  file: 'fx/egret-day-0',
  frames: [...rests, 2, 3, 4, 3, 2].map((i) => `fx/egret-day-${i}`),
  period: 6,
  bolts: { near, rests: 4, restPeriod: 40, wings: 5, ...own },
});

export const BARAY_LIFE = {
  // they go up as the bull wades in, the one farthest ahead first and the others after it at uneven beats
  'egret-first': egret(214, { rests: [5, 6, 6, 5], restPeriod: 47, rise: 1.1 }),
  'egret-second': egret(163, { rests: [0, 1, 0, 0], rise: 1.3 }),
  'egret-late': egret(80, { rests: [5, 5, 0, 5], restPeriod: 53 }),
  'egret-bank': egret(150, { rests: [5, 6, 5, 6], restPeriod: 61, rise: 1.4 }),
};
