// a Span Breaker at the end of an old span (brains/enemy/beat-spans.js)
export const SPAN_BREAKING = {
  // how far off he sees a span worth beating down, to its nearer end
  reach: 160,
  // where he stands, back from its last board, how far he may be shoved from there and still beat it, and how
  // far ahead of him the end of his timber comes down
  back: 12,
  slack: 3,
  ahead: 27,
  // the ticks a blow turns him on the hero before he goes back to work
  cross: 130,
};
