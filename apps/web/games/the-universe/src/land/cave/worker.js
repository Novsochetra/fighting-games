import { buildCave } from './build.js';

self.onmessage = ({ data: { ticket, job } }) => {
  self.postMessage({ ticket, cave: buildCave(job) });
};
