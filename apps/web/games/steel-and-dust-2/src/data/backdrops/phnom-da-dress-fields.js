const framesOf = (name, order) => order.map((frame) => `dress/${name}-${frame}`);

const moving = (name, order, period, sink = 0) => ({
  file: `dress/${name}-${order[0]}`,
  frames: framesOf(name, order),
  period,
  sink,
});

// rice and fronds bend to the right as a gust comes and come up again
const GUST = [0, 1, 2, 1];
// a hanging root comes with it later, and stays longer
const STIR = [0, 0, 1, 2, 2, 1];

// it stands, looks back over its shoulder, stands again and draws its neck in
const EGRET_IDLES = [0, 1, 2, 2, 2, 2, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0];

export const PHNOM_DA_FIELDS_DRESS = {
  'fields-tussock-a': moving('fields-tussock-a', GUST, 20),
  'fields-tussock-c': moving('fields-tussock-c', GUST, 22),
  'fields-causeway': moving('fields-causeway', [0, 1, 2, 3], 13),
  'fields-rail': moving('fields-rail', GUST, 24),
  'fields-bund': moving('fields-bund', GUST, 21),
  'fields-roots-a': moving('fields-roots-a', STIR, 31),
  'fields-roots-b': moving('fields-roots-b', STIR, 27),
  'fields-hang': moving('fields-hang', STIR, 34),
  'fields-clods': {},
  'fields-plug': {},
  'fields-sheaf': { sink: 2 },
  'fields-palm-foot': {},
  'fields-apron': {},
  'fields-lip': {},
  'fields-post-shelf': {},
  'fields-stump': {},
  'fields-toe': moving('fields-toe', GUST, 19),
  'fields-stump-rings': moving('fields-stump-rings', [0, 1, 2, 3], 12),
  'fields-vine-0': moving('fields-vine-0', GUST, 21),
  'fields-vine-1': moving('fields-vine-1', GUST, 26),
  'fields-vine-2': moving('fields-vine-2', GUST, 23),
  'fields-vine-3': moving('fields-vine-3', GUST, 25),
  'fields-curtain-a': moving('fields-curtain-a', STIR, 30),
  'fields-curtain-b': moving('fields-curtain-b', STIR, 26),
  'fields-seep': {},
  'fields-embers': moving('fields-embers', [0, 1, 2, 3], 7, 2),
  'fields-dog': moving('fields-dog', [0, 0, 3, 0, 1, 2, 1, 2, 1, 0, 0, 1, 2, 1], 11, 1),
  'fields-weeds': moving('fields-weeds', [0, 1, 2, 3], 14, 2),
  'fields-post-ledge': moving('fields-post-ledge', STIR, 33),
  'fields-canoe': moving('fields-canoe', [0, 1, 2, 3], 14, 2),
  'fields-egret': moving('fields-egret', EGRET_IDLES, 14, 2),
  'fields-palm': moving('fields-palm', [0, 0, 1, 2, 2, 1], 23, 2),
  'fields-palm-lean': moving('fields-palm-lean', [0, 1, 2, 2, 1, 0], 17),
  'fields-gate': {},
  'fields-lintel': {},
  'fields-arch': {},
  'fields-recess': {},
  'fields-steps': {},
  'fields-jamb-l': {},
  'fields-jamb-r': {},
  'fields-stakes': {},
  'fields-props': {},
  'fields-stakes-rings': moving('fields-stakes-rings', [0, 1, 2, 3], 11),
  'fields-props-rings': moving('fields-props-rings', [0, 1, 2, 3], 13),
  'fields-hoe': { sink: 3 },
  'fields-trap-lean': { sink: 4 },
  'fields-paddle': { sink: 2 },
  'fields-crate': { sink: 2 },
  'fields-gourd': {},
  'fields-sacks': { sink: 2 },
  'fields-beam': {},
  'fields-post-stage': {},
  'fields-post-levee': moving('fields-post-levee', STIR, 36),
  'fields-post-shored': {},
  'fields-post-rooted': moving('fields-post-rooted', STIR, 29),
  'fields-post-slid': {},
  'fields-join-l': {},
  'fields-join-r': {},
  'fields-hearth': { sink: 1 },
  'fields-lilies': {},
  'fields-rick': { sink: 2 },
  'fields-roof': {},
  'fields-rack': {},
  'fields-bank-mid': moving('fields-bank-mid', GUST, 17),
  'fields-bank-short': moving('fields-bank-short', GUST, 21),
  'fields-rows-short': moving('fields-rows-short', GUST, 16),
  'fields-net': moving('fields-net', [0, 1, 2, 3], 38),
  'fields-tarp': moving('fields-tarp', [0, 1, 2, 3], 13),
  'fields-krama': moving('fields-krama', [0, 1, 2, 3], 8, 2),
};

export const PHNOM_DA_FIELDS_DECKS = {
  pdFieldsWatch64: { file: 'decks/pdFieldsWatch64', walk: 0, sink: 0 },
  pdFieldsStage64: { file: 'decks/pdFieldsStage64', walk: 0, sink: 0 },
  pdBoatTrestle: { file: 'dress/fields-boat-rack', walk: 3, sink: 0 },
};
