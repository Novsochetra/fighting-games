// Two short loops, eight steps to a bar. Digits pick a note of the scale from its root up, `-` holds
// a rest, and letters pick a drum. The scale is the five notes a roneat plays by.
export const SCALE = [0, 2, 4, 7, 9];

export const TUNES = {
  menu: {
    tempo: 92,
    root: 196,
    bars: 8,
    roneat: '5-7-8-7-5-4-5---4-5-7-5-4-2-4---5-7-8-7-9-8-7---5-4-2-4-5-------',
    under: '0---2---0---2---4---2---1---1---0---2---4---2---1---1---0---0---',
    bass: '0-------0-------4-------4-------3-------3-------1-------0-------',
    drums: 't-------s---t---t-------s-------t-------s---t---t-------s---s-s-',
  },
  flight: {
    tempo: 148,
    root: 146.83,
    bars: 8,
    roneat: '7--7--8-7-5-4-5-7--7--8-9-8-7-5-4--4--5-7-5-4-2-5--5--7-5-4-2-0-',
    under: '0-2-0-2-0-2-0-2-1-3-1-3-1-3-1-3-2-4-2-4-2-4-2-4-1-3-1-3-0-2-0-2-',
    bass: '00-00-0000-00-0033-33-3333-33-3344-44-4444-44-4411-11-1100-00-00',
    drums: 'k-h-s-h-k-khs-h-k-h-s-h-k-khs-hsk-h-s-h-k-khs-h-k-h-s-hhk-khs-ss',
  },
};
