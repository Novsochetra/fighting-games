// the live service's address for a page: `liveUrl` is its https:// (or http:// on a dev Mac) root
export function padSocketUrl(liveUrl, query) {
  const url = new URL('/api/pad', liveUrl);
  url.protocol = url.protocol === 'https:' ? 'wss:' : 'ws:';
  for (const [name, value] of Object.entries(query)) {
    url.searchParams.set(name, value);
  }

  return url.href;
}

function readMessage(event) {
  try {
    return JSON.parse(event.data);
  } catch {
    return null;
  }
}

// `onClose` hears the word the service closed with, which a page turns into its own words
export function openRelay({ WebSocket, url, onMessage, onClose }) {
  const socket = new WebSocket(url);

  socket.addEventListener('message', (event) => {
    const message = readMessage(event);
    if (message) {
      onMessage(message);
    }
  });
  socket.addEventListener('close', (event) => onClose(event.reason || 'lost'));

  return {
    send(message) {
      if (socket.readyState === WebSocket.OPEN) {
        socket.send(JSON.stringify(message));
      }
    },

    close: () => socket.close(),
  };
}
