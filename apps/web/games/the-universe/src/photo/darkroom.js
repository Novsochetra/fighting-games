const openWorker = () => new Worker(new URL('./worker.js', import.meta.url), { type: 'module' });

// Making the file of a big picture takes seconds, so a worker does it while the game stays smooth.
export function createDarkroom(open = openWorker) {
  let worker = null;

  const ask = (job, input, given = []) =>
    new Promise((resolve, reject) => {
      const { port1: answer, port2: reply } = new MessageChannel();
      worker ??= open();

      worker.onerror = () => {
        worker = null;
        reject(new Error('The photo worker did not start'));
      };
      answer.onmessage = ({ data: { blob, problem } }) => {
        answer.close();
        if (blob) {
          resolve(blob);
        } else {
          reject(new Error(problem));
        }
      };
      worker.postMessage({ job, input }, [reply, ...given]);
    });

  return {
    develop: (picture) =>
      ask('develop', picture, [picture.pixels.buffer, picture.caption].filter(Boolean)),

    asPng: (blob) => ask('asPng', blob),
  };
}
