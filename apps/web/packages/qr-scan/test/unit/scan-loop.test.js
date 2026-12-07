import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { startScanLoop } from '../../src/scan-loop.js';

const video = (readyState = 4) => ({ readyState, videoWidth: 640 });

// a reader that reads, frame by frame, the texts it is given (null for a frame with no code)
const readerOf = (texts) => ({ read: vi.fn(async () => texts.shift() ?? null) });

function startLoop({
  frame = video(),
  texts = [],
  accept = (text) => (text.startsWith('ok') ? text.slice(3) : null),
}) {
  const handlers = { accept, onFound: vi.fn(), onMiss: vi.fn() };
  const reader = readerOf(texts);
  const stop = startScanLoop({ video: frame, reader, timer: globalThis, handlers });

  return { ...handlers, reader, stop };
}

describe('reading the camera frame by frame', () => {
  beforeEach(() => vi.useFakeTimers());
  afterEach(() => vi.useRealTimers());

  it('stops at the first code it takes, and hands over what it took', async () => {
    const loop = startLoop({ texts: [null, null, 'ok ABCDEF'] });

    await vi.advanceTimersByTimeAsync(1000);

    expect(loop.onFound).toHaveBeenCalledExactlyOnceWith('ABCDEF');
    expect(loop.reader.read).toHaveBeenCalledTimes(3);
  });

  it('tells of a QR code it will not take, and reads on', async () => {
    const loop = startLoop({ texts: ['https://elsewhere.example', 'ok ABCDEF'] });

    await vi.advanceTimersByTimeAsync(1000);

    expect(loop.onMiss).toHaveBeenCalledExactlyOnceWith('https://elsewhere.example');
    expect(loop.onFound).toHaveBeenCalledTimes(1);
  });

  it('reads about seven frames a second, never two at once', async () => {
    const loop = startLoop({});

    await vi.advanceTimersByTimeAsync(1000);

    expect(loop.reader.read.mock.calls.length).toBeGreaterThanOrEqual(6);
    expect(loop.reader.read.mock.calls.length).toBeLessThanOrEqual(8);
  });

  it('waits for the camera’s first frame', async () => {
    const loop = startLoop({ frame: video(1) });

    await vi.advanceTimersByTimeAsync(1000);

    expect(loop.reader.read).not.toHaveBeenCalled();
  });

  it('reads on past a frame the reader failed on', async () => {
    const loop = startLoop({});
    loop.reader.read.mockRejectedValueOnce(new Error('frame lost'));
    loop.reader.read.mockResolvedValueOnce('ok ABCDEF');

    await vi.advanceTimersByTimeAsync(1000);

    expect(loop.onFound).toHaveBeenCalledTimes(1);
  });

  it('reads nothing more once stopped, nor takes the frame it was reading', async () => {
    let finishRead = null;
    const loop = startLoop({});
    loop.reader.read.mockReturnValueOnce(new Promise((resolve) => (finishRead = resolve)));
    await vi.advanceTimersByTimeAsync(0);

    loop.stop();
    finishRead('ok ABCDEF');
    await vi.advanceTimersByTimeAsync(1000);

    expect(loop.onFound).not.toHaveBeenCalled();
    expect(loop.reader.read).toHaveBeenCalledTimes(1);
  });
});
