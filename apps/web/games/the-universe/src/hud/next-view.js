const SAME_VIEW = 0.35;

export function nextView(views, distance) {
  const current = views.findIndex(
    ([, viewDistance]) => Math.abs(Math.log(viewDistance / distance)) < SAME_VIEW,
  );

  return views[(current + 1) % views.length];
}
