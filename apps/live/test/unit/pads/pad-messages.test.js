import { describe, expect, it } from 'vitest';
import { readHostMessage, readPhoneMessage, readSignal } from '../../../src/pads/pad-messages.js';

const json = (message) => JSON.stringify(message);
const candidate = { candidate: 'candidate:1 1 udp 2122260223 x.local 5000 typ host', sdpMid: '0' };

describe('pad messages', () => {
  it('read the buttons a phone holds and its count', () => {
    expect(readPhoneMessage(json({ type: 'pad', held: 0b101, seq: 7, extra: 1 }))).toEqual({
      type: 'pad',
      held: 5,
      seq: 7,
    });
  });

  it('drop a pad message with buttons past the standard pad or a broken count', () => {
    expect(readPhoneMessage(json({ type: 'pad', held: 0x20000, seq: 1 }))).toBeNull();
    expect(readPhoneMessage(json({ type: 'pad', held: 1, seq: -1 }))).toBeNull();
    expect(readPhoneMessage(json({ type: 'pad', held: 1.5, seq: 1 }))).toBeNull();
    expect(readPhoneMessage('not json')).toBeNull();
  });

  it('rebuild a signal from the fields a direct link needs', () => {
    const offer = { description: { type: 'offer', sdp: 'v=0', script: 'x' }, more: 1 };

    expect(readSignal(offer)).toEqual({ description: { type: 'offer', sdp: 'v=0' } });
    expect(readSignal({ candidate: { ...candidate, sdpMLineIndex: 0, foo: 1 } })).toEqual({
      candidate: { ...candidate, sdpMLineIndex: 0 },
    });
    expect(readSignal({ candidate: null })).toEqual({ candidate: null });
  });

  it('drop a signal of an unknown kind or too long', () => {
    expect(readSignal({ description: { type: 'rollback', sdp: '' } })).toBeNull();
    expect(readSignal({ description: { type: 'offer', sdp: 'x'.repeat(20_000) } })).toBeNull();
    expect(readSignal({ candidate: { candidate: 7 } })).toBeNull();
    expect(readSignal({ hello: 1 })).toBeNull();
  });

  it('read the player a phone asks to be, and the player the game says it is', () => {
    expect(readPhoneMessage(json({ type: 'seat', seat: 2, extra: 1 }))).toEqual({
      type: 'seat',
      seat: 2,
    });
    expect(readHostMessage(json({ type: 'seat', slot: 1, seat: 0 }))).toEqual({
      slot: 1,
      message: { type: 'seat', seat: 0 },
    });
  });

  it('drop a player there is no seat for, or one the game tells no phone', () => {
    expect(readPhoneMessage(json({ type: 'seat', seat: 5 }))).toBeNull();
    expect(readPhoneMessage(json({ type: 'seat', seat: '1' }))).toBeNull();
    expect(readHostMessage(json({ type: 'seat', seat: 1 }))).toBeNull();
  });

  it('take from the game only a signal addressed to one slot', () => {
    const data = { candidate: null };

    expect(readHostMessage(json({ type: 'signal', slot: 2, data }))).toEqual({
      slot: 2,
      message: { type: 'signal', data },
    });
    expect(readHostMessage(json({ type: 'signal', data }))).toBeNull();
    expect(readHostMessage(json({ type: 'pad', held: 1, seq: 1 }))).toBeNull();
  });
});
