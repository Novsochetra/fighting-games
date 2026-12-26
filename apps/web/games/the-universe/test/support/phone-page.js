export function phonePage({ isUpright, ...more }) {
  const upright = Object.assign(new EventTarget(), { matches: isUpright });

  return Object.assign(new EventTarget(), more, {
    matchMedia: () => upright,

    turn() {
      upright.matches = !upright.matches;
      upright.dispatchEvent(new Event('change'));
    },
  });
}
