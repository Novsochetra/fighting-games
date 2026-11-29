const CHANNEL = 'pad';

// no STUN or TURN server: a direct link is only for a phone and a game on one network, the relay
// carries the rest, and so nothing about the player goes to anyone else's server
const LOCAL_ONLY = { iceServers: [] };

// a pad that arrives late is worse than one that never comes: the phone sends what it holds again
const UNRELIABLE = { ordered: false, maxRetransmits: 0 };

// signals come through the relay in order, but each step of WebRTC is async: run them one by one
function createPeer({ RTCPeerConnection, signal, onDescription }) {
  const peer = new RTCPeerConnection(LOCAL_ONLY);
  let steps = Promise.resolve();

  peer.addEventListener('icecandidate', (event) => {
    signal({ candidate: event.candidate ? event.candidate.toJSON() : null });
  });

  async function apply(data) {
    if (data.description) {
      await onDescription(peer, data.description);
    } else if (data.candidate) {
      await peer.addIceCandidate(data.candidate);
    }
  }

  // a step that fails leaves the link closed and the relay carrying the pad
  const handle = (data) => {
    steps = steps.then(() => apply(data)).catch(() => {});
  };

  return { peer, handle };
}

function watchChannel(peer, channel, { onOpen, onClose }) {
  channel.addEventListener('open', onOpen);
  channel.addEventListener('close', onClose);
  peer.addEventListener('connectionstatechange', () => {
    if (peer.connectionState === 'failed') {
      peer.close();
      onClose();
    }
  });
}

const linkOf = (peer, handle, channelNow) => ({
  handle,
  isOpen: () => channelNow()?.readyState === 'open',

  send(text) {
    if (channelNow()?.readyState === 'open') {
      channelNow().send(text);
    }
  },

  close: () => peer.close(),
});

export function offerDirectLink({ RTCPeerConnection, signal, onMessage, onOpen, onClose }) {
  const { peer, handle } = createPeer({
    RTCPeerConnection,
    signal,
    onDescription: (from, description) => from.setRemoteDescription(description),
  });
  const channel = peer.createDataChannel(CHANNEL, UNRELIABLE);
  channel.addEventListener('message', (message) => onMessage(message.data));
  watchChannel(peer, channel, { onOpen, onClose });

  peer
    .createOffer()
    .then((offer) => peer.setLocalDescription(offer))
    .then(() => signal({ description: peer.localDescription.toJSON() }))
    .catch(onClose);

  return linkOf(peer, handle, () => channel);
}

async function answerOffer(peer, description, signal) {
  await peer.setRemoteDescription(description);
  await peer.setLocalDescription(await peer.createAnswer());
  signal({ description: peer.localDescription.toJSON() });
}

export function answerDirectLink({ RTCPeerConnection, signal, onMessage, onOpen, onClose }) {
  let channel = null;
  const { peer, handle } = createPeer({
    RTCPeerConnection,
    signal,
    onDescription: (from, description) => answerOffer(from, description, signal),
  });

  peer.addEventListener('datachannel', (event) => {
    channel = event.channel;
    channel.addEventListener('message', (message) => onMessage(message.data));
    watchChannel(peer, channel, { onOpen, onClose });
  });

  return linkOf(peer, handle, () => channel);
}
