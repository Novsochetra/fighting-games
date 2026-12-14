export const CRAB_TELL = {
  sprite: 'crab-tell',
  period: 120,
  twitch: 8,
  glintRange: 120,
  burst: 'grit',
  flush: 'crab-run',
  flushTicks: 6,
};

// on the pier's dark tarred covers a pale ghost crab, which reads where the coconut crab did not
export const PALE_CRAB_TELL = { ...CRAB_TELL, sprite: 'crabpale-tell', flush: 'crabpale-run' };

export const GULL_TELL = {
  sprite: 'gull-tell',
  period: 130,
  twitch: 8,
  glintRange: 120,
  burst: 'grit',
  flush: 'gull-flight',
  flushTicks: 6,
  flushRise: 0.6,
  flees: true,
};

export const FIREFLY_TELL = {
  sprite: 'firefly-tell',
  period: 110,
  twitch: 10,
  glintRange: 120,
  burst: 'leaves',
  flush: 'firefly-burst',
  flushTicks: 6,
  flushRise: 0.4,
  flees: true,
};

export const cover = (width, height, extra = {}) => ({ width, height, ...extra });
