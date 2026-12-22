import { clamp } from '../lib/scalar.js';

function startWorker() {
  const worker = new Worker(new URL('./world-worker.js', import.meta.url), { type: 'module' });

  const run = (name, input) =>
    new Promise((resolve, reject) => {
      worker.onmessage = ({ data }) =>
        data.error ? reject(new Error(data.error)) : resolve(data.result);
      worker.onerror = (event) => reject(new Error(event.message || 'A world worker failed'));
      worker.postMessage({ name, input });
    });

  return { run, stop: () => worker.terminate() };
}

// A browser that refuses module workers builds the world on the page, with a pause between jobs.
async function startOnPage() {
  const { runJob } = await import('./jobs.js');

  const run = async (name, input) => {
    await new Promise((resolve) => setTimeout(resolve, 0));

    return runJob(name, input);
  };

  return [{ run, stop: () => {} }];
}

async function openCrew() {
  const count = clamp((navigator.hardwareConcurrency || 4) - 1, 2, 7);

  try {
    const crew = Array.from({ length: count }, startWorker);
    await crew[0].run('ping', {});

    return crew;
  } catch {
    return startOnPage();
  }
}

function createQueue(crew, onDone) {
  const idle = [...crew];
  const waiting = [];

  const start = (worker, { name, input, resolve, reject }) =>
    worker
      .run(name, input)
      .then((result) => {
        onDone(name);
        resolve(result);
      }, reject)
      .finally(() => {
        idle.push(worker);
        next();
      });

  const next = () => {
    while (idle.length && waiting.length) {
      start(idle.pop(), waiting.shift());
    }
  };

  return (name, input) =>
    new Promise((resolve, reject) => {
      waiting.push({ name, input, resolve, reject });
      next();
    });
}

export async function createPool({ world, onDone }) {
  const crew = await openCrew();
  const add = createQueue(crew, onDone);

  return {
    size: crew.length,
    run: (name, input = {}) => add(name, { world, ...input }),
    stop: () => crew.forEach((worker) => worker.stop()),
  };
}
