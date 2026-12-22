export const CROW_TELL = {
  sprite: 'crow-tell',
  period: 120,
  twitch: 8,
  glintRange: 120,
  burst: 'leaves',
  flush: 'crow-flight',
  flushTicks: 6,
  flushRise: 0.6,
  flees: true,
};

export const RAT_TELL = {
  sprite: 'rat-tell',
  period: 140,
  twitch: 10,
  glintRange: 120,
  burst: 'grit',
  flush: 'rat-run',
  flushTicks: 8,
};

export const cover = (width, height, extra = {}) => ({ width, height, ...extra });
