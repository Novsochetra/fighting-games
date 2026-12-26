export function fainter(painter, share) {
  return {
    ...painter,

    alpha(value) {
      return painter.alpha(value * share);
    },
  };
}
