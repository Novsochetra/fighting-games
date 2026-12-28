import { showMarksStatus } from './marks-panel.js';

const LOOK_MS = 500;

const pause = () => new Promise((resolve) => setTimeout(resolve, LOOK_MS));

function show({ panel }, { state, words }) {
  const isWorking = state === 'working';
  panel.check.disabled = isWorking;
  if (isWorking) {
    showMarksStatus(panel, `${words}…`);
  } else if (state === 'failed') {
    showMarksStatus(panel, `The check stopped. ${words}`, 'bad');
  }
}

// the check goes on in the server, also when this page is loaded again meanwhile
export async function followCheck(context) {
  const { client, panel } = context;
  let job = await client.job();
  const wasWorking = job.state === 'working';
  while (job.ok && job.state === 'working') {
    show(context, job);
    await pause();
    job = await client.job();
  }

  if (wasWorking) {
    show(context, job.ok ? job : { state: 'failed', words: job.message });
    panel.check.disabled = false;
  }

  if (wasWorking && job.state === 'done') {
    showMarksStatus(panel, 'Checked.', 'good');
    await context.reload();
  }
}

export async function checkZone(context, place) {
  const { client, panel } = context;
  panel.check.disabled = true;
  const answer = await client.startCheck(place);
  if (!answer.ok) {
    panel.check.disabled = false;
    showMarksStatus(panel, answer.message, 'bad');
    return;
  }

  await followCheck(context);
}
