const openWorker = () =>
  new Worker(new URL('./bank-worker.js', import.meta.url), { type: 'module' });

// has the sounds made off the page's thread, where a big one held up five frames of a phone
export function orderTakes({ orders, sampleRate }, { onMade, onFail }) {
  try {
    const worker = openWorker();

    let left = orders.length;
    worker.onmessage = ({ data }) => {
      onMade(data);
      left -= 1;
      if (!left) {
        worker.terminate();
      }
    };

    worker.onerror = () => {
      worker.terminate();
      onFail();
    };

    worker.postMessage({ orders, sampleRate });
  } catch {
    onFail();
  }
}
