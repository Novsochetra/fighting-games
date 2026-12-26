// The layers of the three scenes on the open lake are each one long picture, laid so that a column
// is on the screen at `column - (camera - first) * parallax`; `lead` is how far before the zone's
// left wall the camera stands when the scene first shows, so the picture starts on the screen's left.
export function lakeLayers(prefix, lead) {
  const standing = (part, parallax, extra = {}) => ({
    name: `${prefix}-${part}`,
    parallax,
    anchor: 'zone',
    shiftX: Math.round(-lead * parallax),
    once: true,
    fade: true,
    ...extra,
  });

  return {
    standing,
    front: (parallax) => standing('front', parallax, { uncut: true }),
  };
}

// the reflections under `top` slide a pixel to and fro
export const shimmer = (top, period) => ({ ripple: { top, amount: 1, period } });
