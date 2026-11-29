import { FakeChannel } from './fake-channel.js';

// Two devices' WebRTC, joined in memory: an offer names the peer that made it, and the answer to it
// opens a channel between the two. `apart` keeps them from ever meeting, as on two networks.
const peers = new Map();
let lastId = 0;

function join(offerer, answerer) {
  const near = offerer.channel;
  const far = new FakeChannel(near.label);
  near.other = far;
  far.other = near;
  answerer.channel = far;
  answerer.dispatchEvent(Object.assign(new Event('datachannel'), { channel: far }));
  near.open();
  far.open();
}

export function fakeRtc({ apart = false } = {}) {
  return class FakePeerConnection extends EventTarget {
    constructor(config) {
      super();
      this.config = config;
      this.id = ++lastId;
      this.channel = null;
      peers.set(this.id, this);
    }

    createDataChannel(label, options) {
      this.channel = new FakeChannel(label);
      this.channelOptions = options;

      return this.channel;
    }

    async createOffer() {
      return { type: 'offer', sdp: String(this.id) };
    }

    async createAnswer() {
      return { type: 'answer', sdp: String(this.id) };
    }

    async setLocalDescription(description) {
      this.localDescription = { ...description, toJSON: () => ({ ...description }) };
      this.dispatchEvent(Object.assign(new Event('icecandidate'), { candidate: null }));
    }

    async setRemoteDescription(description) {
      const other = peers.get(Number(description.sdp));
      if (description.type === 'answer' && !apart) {
        join(this, other);
      }
    }

    async addIceCandidate() {}

    close() {
      this.channel?.close();
      this.channel?.other?.close();
    }
  };
}
