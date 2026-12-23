const CLIPS = 'assets/audio/score/';
const ANSWERS_BPM = 108;
const LADDER_NOTES = 10;

const barAt = (bpm) => 240000 / bpm;
const answerAt = (bar, bars = 1) => [bar * barAt(ANSWERS_BPM), bars * barAt(ANSWERS_BPM)];

// one set for every song, in the scale they all keep to
const ANSWERS = {
  file: `${CLIPS}answers.mp3`,
  level: 0.8,
  clips: {
    ...Object.fromEntries(
      Array.from({ length: LADDER_NOTES }, (_, step) => [`hit${step}`, answerAt(step)]),
    ),
    rank: answerAt(LADDER_NOTES),
    down: answerAt(LADDER_NOTES + 1),
    cleared: answerAt(LADDER_NOTES + 2, 2),
    heart: answerAt(LADDER_NOTES + 4),
  },
};

// how loud each layer is with nobody about, in a fight and at its worst
const LOUD = { walk: [1, 0.8, 0.75], fight: [0, 1, 1], fierce: [0, 0, 1] };

// sixteen bars on a loop. Its layers are one song, so they start together and only their loudness
// changes
export const songOf = (name, { bpm, layers = Object.keys(LOUD) }) => ({
  bpm,
  // the loop sits inside its file with a little of itself on both ends, so the silence an MP3
  // decoder adds in front never reaches the seam
  loop: [100, 16 * barAt(bpm)],
  layers: Object.fromEntries(layers.map((layer) => [`${CLIPS}${name}-${layer}.mp3`, LOUD[layer]])),
  answers: ANSWERS,
});
