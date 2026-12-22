import { vi } from 'vitest';

const setting = () => ({
  value: 0,
  setValueAtTime: vi.fn(),
  setTargetAtTime: vi.fn(),
  exponentialRampToValueAtTime: vi.fn(),
});

const part = (extra) => ({ connect: (next) => next, start: vi.fn(), stop: vi.fn(), ...extra });

class FakeContext {
  constructor() {
    Object.assign(this, { state: 'suspended', currentTime: 0, sampleRate: 100, destination: {} });
    this.oscillators = [];
    this.buffers = [];
  }

  createBuffer(_channels, length) {
    return { getChannelData: () => new Float32Array(length) };
  }

  createBufferSource() {
    const source = part({ buffer: null });
    this.buffers.push(source);

    return source;
  }

  createOscillator() {
    const source = part({ frequency: setting() });
    this.oscillators.push(source);

    return source;
  }

  createBiquadFilter() {
    return part({ frequency: setting(), Q: setting() });
  }

  createGain() {
    return part({ gain: setting() });
  }

  createDynamicsCompressor() {
    return part();
  }

  resume() {
    this.state = 'running';
  }

  suspend() {
    this.state = 'suspended';
  }
}

export function audioWindow() {
  const contexts = [];
  function AudioContext() {
    const context = new FakeContext();
    contexts.push(context);

    return context;
  }

  return { window: { AudioContext, navigator: {} }, contexts };
}
