// one end of a fake data channel, whose sends arrive at `other`
export class FakeChannel extends EventTarget {
  constructor(label) {
    super();
    this.label = label;
    this.readyState = 'connecting';
    this.other = null;
    this.sent = [];
  }

  send(text) {
    this.sent.push(text);
    const other = this.other;
    queueMicrotask(() => other.dispatchEvent(Object.assign(new Event('message'), { data: text })));
  }

  open() {
    this.readyState = 'open';
    this.dispatchEvent(new Event('open'));
  }

  close() {
    if (this.readyState !== 'closed') {
      this.readyState = 'closed';
      this.dispatchEvent(new Event('close'));
    }
  }
}
