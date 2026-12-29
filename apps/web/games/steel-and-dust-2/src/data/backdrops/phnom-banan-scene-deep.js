const standing = (name, parallax) => ({ name, parallax, anchor: 'zone', once: true, fade: true });

// the fall pours on its own: the painted streaks a step further down in every frame
const FALL = { name: 'deep-fall-flow', x: 260, y: 0, frames: 16, period: 3 };

export const DEEP_SCENE = {
  // between the hoist and the towers, so nothing of the cave stands in the evening sky up there
  cutAt: 1302,
  // and it begins half way down the fall, or its slow columns would stand in the shrine cave
  cutOwnStart: true,
  plate: { name: 'deep-dusk-far', parallax: 0.1 },
  grade: { multiply: ['slate', 0.12], sun: ['amber', 0.05, 'left'] },
  // the haze is the diggers' old line over the water, far off, its lamps still burning
  layers: [{ ...standing('deep-dusk-columns', 0.4), flow: FALL }, standing('deep-haze', 0.62)],
  fronts: [standing('deep-front', 1.2)],
  ambient: [],
};
