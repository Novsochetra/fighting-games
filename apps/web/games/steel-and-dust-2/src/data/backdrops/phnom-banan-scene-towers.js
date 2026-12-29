// one screen at evening: the sky keeps the day's last amber low over the plain, and the five towers
// stand whole on the crown of the hill behind the paving, clear of the bars at the screen's top
const standing = (name, parallax) => ({ name, parallax, anchor: 'zone', once: true, fade: true });

// the frame begins 56 before the wall, so its outer end stays off the screen as the hoist arrives
const framing = (name, parallax) => ({ ...standing(name, parallax), shiftX: -56 });

export const TOWERS_SCENE = {
  plate: { name: 'evening-sky', parallax: 0.03 },
  grade: { multiply: ['evening', 0.06], sun: ['amberRim', 0.08, 'left'] },
  layers: [
    standing('evening-clouds', 0.04),
    standing('evening-plain', 0.06),
    standing('evening-five', 0.3),
  ],
  fronts: [framing('towers-front', 1.15)],
  ambient: [],
};
