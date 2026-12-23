// 17 buttons of the standard gamepad, one bit each
const ALL_BUTTONS = 0x1ffff;
const MAX_SEQ = 2 ** 31;
const MAX_SDP = 12_000;
const MAX_CANDIDATE = 600;
const DESCRIPTION_TYPES = ['offer', 'answer'];
// as many players as a standard gamepad game seats; 0 is no player yet
const MAX_SEAT = 4;

const isWhole = (value, max) => Number.isInteger(value) && value >= 0 && value <= max;

function readJson(raw) {
  try {
    return JSON.parse(String(raw));
  } catch {
    return null;
  }
}

function readDescription(description) {
  const fits =
    DESCRIPTION_TYPES.includes(description?.type) &&
    typeof description.sdp === 'string' &&
    description.sdp.length <= MAX_SDP;

  return fits ? { type: description.type, sdp: description.sdp } : null;
}

const isCandidate = (candidate) =>
  typeof candidate?.candidate === 'string' &&
  candidate.candidate.length <= MAX_CANDIDATE &&
  (candidate.sdpMid === null || typeof candidate.sdpMid === 'string') &&
  (candidate.sdpMLineIndex === null || isWhole(candidate.sdpMLineIndex, 64));

function readCandidate(candidate) {
  if (candidate === null) {
    return { candidate: null };
  }

  if (!isCandidate(candidate)) {
    return null;
  }

  return {
    candidate: {
      candidate: candidate.candidate,
      sdpMid: candidate.sdpMid?.slice(0, 32) ?? null,
      sdpMLineIndex: candidate.sdpMLineIndex,
    },
  };
}

// What two devices tell each other to open a direct link, rebuilt from the fields WebRTC needs, so
// the relay never passes on anything else a page put in
export function readSignal(data) {
  if (data && 'description' in data) {
    const description = readDescription(data.description);

    return description && { description };
  }

  return data && 'candidate' in data ? readCandidate(data.candidate) : null;
}

const readSeat = (message) =>
  message?.type === 'seat' && isWhole(message.seat, MAX_SEAT)
    ? { type: 'seat', seat: message.seat }
    : null;

function readSignalMessage(message) {
  const data = message?.type === 'signal' && readSignal(message.data);

  return data ? { type: 'signal', data } : null;
}

export function readPhoneMessage(raw) {
  const message = readJson(raw);

  if (
    message?.type === 'pad' &&
    isWhole(message.held, ALL_BUTTONS) &&
    isWhole(message.seq, MAX_SEQ)
  ) {
    return { type: 'pad', held: message.held, seq: message.seq };
  }

  return readSeat(message) ?? readSignalMessage(message);
}

export function readHostMessage(raw) {
  const message = readJson(raw);
  const said = readSeat(message) ?? readSignalMessage(message);

  return said && Number.isInteger(message.slot) ? { slot: message.slot, message: said } : null;
}
