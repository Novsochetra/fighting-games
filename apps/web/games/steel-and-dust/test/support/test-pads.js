const START = 9;

// a gamepad in the hand of a test, with the buttons it holds by their index
export function testPad(index, held = [], id = `Pad ${index}`) {
  const buttons = Array.from({ length: 17 }, (_, button) => {
    const pressed = held.includes(button);

    return { pressed, value: pressed ? 1 : 0 };
  });

  return { index, id, connected: true, mapping: 'standard', buttons, axes: [] };
}

export const startingPad = (index) => testPad(index, [START]);
