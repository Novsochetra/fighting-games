const BAR = 16;
// a wave's end is not yet peace: the drums wait this long for the next one
const COOL_STEPS = 12;
const HEARTBEAT = { 0: 1, 3: 0.65 };

// `next` is when the next sixteenth falls, `since` when the part now played was come to
export const createConductor = () => ({
  section: null,
  since: 0,
  step: 0,
  next: 0,
  heat: 0,
  cool: 0,
});

export const stepSeconds = ({ bpm }) => 60 / bpm / 4;

function followHeat(conductor, heat) {
  if (heat >= conductor.heat) {
    Object.assign(conductor, { heat, cool: 0 });

    return;
  }

  conductor.cool += 1;
  if (conductor.cool > COOL_STEPS) {
    Object.assign(conductor, { heat, cool: 0 });
  }
}

function followSection(conductor, section) {
  const isBar = conductor.step % BAR === 0;
  if (conductor.section !== section && (isBar || !conductor.section)) {
    Object.assign(conductor, { section, step: 0, since: conductor.next });
  }
}

export function nextStep(conductor, { score, mood }) {
  followHeat(conductor, mood.heat);
  followSection(conductor, mood.section);
  const knock = mood.tone === 'danger' && HEARTBEAT[conductor.step % 8];
  const clips = knock ? [{ clip: 'heart', level: knock, start: conductor.next }] : [];
  conductor.step += 1;
  conductor.next += stepSeconds(score[conductor.section]);

  return clips;
}
