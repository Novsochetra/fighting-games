import { Engine } from './engine.js';
const channel = new MessageChannel(),
  queue = [];
channel.port1.onmessage = () => queue.shift()();
const engine = new Engine(
  (m, move) => self.postMessage(m, move || []),
  (f) => {
    queue.push(f);
    channel.port2.postMessage(0);
  },
);
self.onmessage = (e) => engine.handle(e.data);
self.postMessage({ type: 'ready' });
