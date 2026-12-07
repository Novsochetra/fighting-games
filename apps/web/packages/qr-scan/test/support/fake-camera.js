import { vi } from 'vitest';

export function fakeStream() {
  const track = { stop: vi.fn() };

  return { track, getTracks: () => [track] };
}

// a navigator whose camera answers when the test says: `allow` gives the stream, `refuse` an error
export function fakeNavigator() {
  const camera = { stream: fakeStream() };
  const waiting = new Promise((resolve, reject) => {
    camera.allow = () => resolve(camera.stream);
    camera.refuse = (name) => reject(Object.assign(new Error(name), { name }));
  });
  camera.getUserMedia = vi.fn(() => waiting);

  return { navigator: { mediaDevices: { getUserMedia: camera.getUserMedia } }, camera };
}

// happy-dom's video takes only a real MediaStream and plays nothing, so the test's plays its stream
// at once and shows no frame until `showFrame`
export function fakeVideo(video) {
  Object.defineProperty(video, 'srcObject', { value: null, writable: true });
  video.play = vi.fn(() => Promise.resolve());
}

export function showFrame(video, { width, height }) {
  Object.defineProperties(video, {
    readyState: { value: 4, configurable: true },
    videoWidth: { value: width, configurable: true },
    videoHeight: { value: height, configurable: true },
  });
}
