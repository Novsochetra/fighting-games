// the camera's offset into a zone as its scene first shows
const LEAD = 300;

// each picture of a zone hangs where its design in Pixelize shows it: its `left` edge there, and the
// place on the way (`seen`) whose view was drawn, as a slower layer lies elsewhere at any other; a
// zone reached by a ride has its design begin elsewhere than on the road before it (`lead`)
export const hungIn =
  (zone, { lead = LEAD } = {}) =>
  (name, parallax, { left, seen = 0, ...extra }) => ({
    name: `${zone}-${name}`,
    parallax,
    anchor: 'zone',
    shiftX: Math.round(left - seen * (1 - parallax) - lead * parallax),
    once: true,
    fade: true,
    ...extra,
  });
