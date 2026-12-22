import { runJob } from './jobs.js';

function buffersIn(value, found = new Set()) {
  if (ArrayBuffer.isView(value)) {
    found.add(value.buffer);
  } else if (value && typeof value === 'object') {
    Object.values(value).forEach((item) => buffersIn(item, found));
  }

  return found;
}

self.onmessage = ({ data }) => {
  try {
    const result = runJob(data.name, data.input);
    self.postMessage({ result }, [...buffersIn(result)]);
  } catch (error) {
    self.postMessage({ error: String(error) });
  }
};
