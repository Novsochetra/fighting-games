import { asPng, develop } from './develop.js';

const JOBS = { develop, asPng };

self.onmessage = async ({ data: { job, input }, ports: [reply] }) => {
  try {
    reply.postMessage({ blob: await JOBS[job](input) });
  } catch (error) {
    reply.postMessage({ problem: error.message });
  }
};
