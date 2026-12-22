// the word in the close is all a page is told; each game turns it into its own words
const CLOSE_CODES = {
  'bad-name': 4400,
  'no-room': 4404,
  full: 4409,
  'slow-down': 4429,
  busy: 4503,
  closed: 4000,
};

export function closeWith(socket, reason) {
  socket.close(CLOSE_CODES[reason] ?? 4000, reason);
}

export function sendTo(socket, message) {
  if (socket.readyState === socket.OPEN) {
    socket.send(JSON.stringify(message));
  }
}
