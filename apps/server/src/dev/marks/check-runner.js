const IDLE = { state: 'idle', words: '', game: null, scene: null, zone: null };

// one check at a time, as each drives a browser of its own
export function createCheckRunner({ scansRoot, scan, runChecker }) {
  let job = IDLE;
  const report = (words) => (job = { ...job, words });

  async function check({ address, game, scene, zone }) {
    const { folder } = await scan({ address, scansRoot, game, scene, zone, report });

    report('Looking for weird spots');
    await runChecker(['check', folder, '--zone', zone]);
  }

  function start({ address, ...place }) {
    if (job.state === 'working') {
      return false;
    }

    job = { ...IDLE, ...place, state: 'working', words: 'Starting' };
    check({ address, ...place }).then(
      () => (job = { ...job, state: 'done', words: '' }),
      (error) => (job = { ...job, state: 'failed', words: error.message }),
    );

    return true;
  }

  return { start, job: () => job };
}
