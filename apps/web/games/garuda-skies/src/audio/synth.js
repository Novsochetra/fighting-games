const SILENT = 0.0001;

function swell(gain, { start, seconds, volume, rise = 0.01 }) {
  gain.setValueAtTime(SILENT, start);
  gain.exponentialRampToValueAtTime(Math.max(volume, SILENT * 2), start + rise);
  gain.exponentialRampToValueAtTime(SILENT, start + seconds);
}

function slide(setting, { from, upto = from, start, seconds }) {
  setting.setValueAtTime(from, start);
  setting.exponentialRampToValueAtTime(upto, start + seconds);
}

export class Synth {
  constructor({ context, noise }, out) {
    Object.assign(this, { context, noise, out });
  }

  hiss(type, frequency, resonance = 0.7) {
    const source = this.context.createBufferSource();
    const filter = this.context.createBiquadFilter();
    const gain = this.context.createGain();
    source.buffer = this.noise;
    source.loop = true;
    filter.type = type;
    filter.frequency.value = frequency;
    filter.Q.value = resonance;
    gain.gain.value = 0;
    source.connect(filter).connect(gain).connect(this.out);
    source.start(0, Math.random());

    return { source, filter, gain };
  }

  hum(type, frequency) {
    const source = this.context.createOscillator();
    const gain = this.context.createGain();
    source.type = type;
    source.frequency.value = frequency;
    gain.gain.value = 0;
    source.connect(gain).connect(this.out);
    source.start();

    return { source, gain };
  }

  burst({ type, resonance, delay = 0, ...shape }) {
    const start = this.context.currentTime + delay;
    const { source, filter, gain } = this.hiss(type, shape.from, resonance);
    slide(filter.frequency, { ...shape, start });
    swell(gain.gain, { ...shape, start });
    source.stop(start + shape.seconds + 0.05);
  }

  tone({ type = 'sine', delay = 0, ...shape }) {
    const start = this.context.currentTime + delay;
    const { source, gain } = this.hum(type, shape.from);
    slide(source.frequency, { ...shape, start });
    swell(gain.gain, { ...shape, start });
    source.stop(start + shape.seconds + 0.05);
  }
}
